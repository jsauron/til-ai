"""Render independently sourced, dated comparisons for the French README."""
import json
from datetime import date
from urllib.parse import urlsplit
from html import escape
from pathlib import Path


def fr(value: float) -> str:
    return f"{value:.1f}".replace(".", ",")


def cost(incoming: float, outgoing: float) -> float:
    return 2 * incoming + 0.5 * outgoing


def chart(key: str, panel: dict) -> str:
    height = 105 + 37 * len(panel["rows"])
    title = escape(panel["title"])
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {height}" '
             f'width="840" height="{height}" role="img" aria-label="{title}">',
             '<rect width="100%" height="100%" rx="16" fill="#101b29"/>']

    def label(x: int, y: int, value: str, size: int = 16, color: str = "#edf5fa") -> None:
        parts.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" '
                     f'font-size="{size}" fill="{color}">{escape(value)}</text>')

    label(24, 35, panel["title"], 22)
    label(24, 62, panel["subtitle"], 16, "#b8cce1")
    def score(row):
        return round(row[1] + (row[2] if key == "rag" else 0), 8)

    rows = sorted(panel["rows"], key=score, reverse=True)
    for i, (name, value, extra) in enumerate(rows):
        if not i or score(rows[i]) != score(rows[i-1]):
            rank = i + 1
        y = 101 + i * 37
        label(12, y, f"{rank}.", 13, "#91baff")
        label(39, y, name, 14)
        gain = extra if key == "rag" else 0
        if not 0 <= value <= value + gain <= 100:
            raise ValueError(name)
        for start, width, color in [(0, 100, "#243448"), (0, value, "#79b6ff"),
                                    (value, gain, "#54dfbe")]:
            parts.append(f'<rect x="{285 + start*3.5}" y="{y-13}" width="{width*3.5}" '
                         f'height="14" rx="3" fill="{color}"/>')
        if key == "rag":
            label(650, y, f"{fr(value)} → {fr(value + gain)}")
            label(757, y, f"+{fr(gain)}", 15, "#54dfbe")
        else:
            label(650, y, fr(value))
            label(713, y, extra, 15, "#54dfbe")
    return "\n".join(parts + ["</svg>", ""])


def changes(root, data):
    history = root / "data/releves"
    earlier = sorted(p for p in history.glob("????-??-??.json") if p.stem < data["checked"])
    if not earlier:
        return ["Premier relevé. Les variations apparaîtront après un deuxième contrôle.", ""]
    path = earlier[-1]
    old = json.loads(path.read_text())
    if old["checked"] != path.stem:
        raise ValueError("Date du relevé incohérente")
    before = {(p, m): (a, b) for p, m, a, b in old["prices"]}
    rows = []
    for p, m, a, b in data["prices"]:
        if data["verified"][p] != data["checked"]:
            continue
        if (p, m) not in before:
            rows.append(f"- {p} · {m} ajouté au comparatif.")
        elif before[p, m] != (a, b):
            x, y = before[p, m]
            rows.append(f"- {p} · {m} depuis le {old['verified'][p]} — entrée {x} → {a} $, "
                        f"sortie {y} → {b} $ par million de jetons.")
    if not rows:
        return [f"Aucun changement relevé parmi les tarifs revérifiés depuis le {path.stem}.", ""] if any(
            data["verified"][p] == data["checked"] for p in data["links"]) else [
            "Aucun fournisseur revérifié pour cette édition.", ""]
    return [f"**Évolution depuis le [relevé du {path.stem}](data/releves/{path.name})**", "", *rows, ""]


def consensus(studies, day):
    current = []
    labs, hosts = set(), set()
    for study in studies:
        published = date.fromisoformat(study["date"])
        checked = date.fromisoformat(study["checked"])
        if not published <= checked <= day:
            raise ValueError("Dates de benchmark incohérentes")
        if (day - published).days > 90 or checked != day:
            continue
        host = urlsplit(study["url"]).hostname
        if not host or not study["url"].startswith("https://"):
            raise ValueError("Source invalide")
        lab = study["lab"].strip().casefold()
        if not lab or lab in labs or host in hosts:
            continue
        labs.add(lab)
        hosts.add(host)
        scores = dict(study["rows"])
        if len(scores) != len(study["rows"]) or not all(0 <= v <= 100 for v in scores.values()):
            raise ValueError("Série invalide")
        current.append(scores)
    if len(current) < 2 or len({s["protocol"] for s in studies}) != 1:
        return []
    common = set.intersection(*(set(c) for c in current))
    if len(common) < 2:
        return []
    return [(name, sum(c[name] for c in current)/len(current), f"{len(current)} études")
            for name in sorted(common)]


def price_chart(data):
    rows = sorted(data["prices"], key=lambda row: cost(*row[2:]))
    peak = max((cost(a,b) for _,_,a,b in rows), default=0) or 1
    height = 112 + 45 * len(rows)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" role="img" aria-labelledby="title">',
             '<title id="title">Coût de 1 000 requêtes en dollars, du moins cher au plus cher</title>',
             '<rect width="100%" height="100%" rx="16" fill="#101b29"/>',
             '<g font-family="Arial,sans-serif" fill="#ecf4ff" font-size="16">',
             '<text x="24" y="34" font-size="22" font-weight="bold">Coût de 1 000 requêtes · USD</text>',
             '<text x="24" y="62" fill="#93c5fd">Entrée · 2 000 jetons</text>',
             '<text x="220" y="62" fill="#5eead4">Sortie · 500 jetons</text>',
             '<text x="872" y="62" text-anchor="end">Dernier contrôle</text>']
    previous = None
    for i, (provider, model, a, b) in enumerate(rows):
        total = cost(a,b)
        if total != previous:
            rank = i+1
        previous = total
        y = 100 + 45*i
        w = 350 * 2*a / peak
        h = 350 * 0.5*b / peak
        stamp = data["verified"][provider]
        color = "#facc15" if stamp != data["checked"] else "#bdcce1"
        parts.extend([f'<text x="24" y="{y}">{rank}. {escape(provider)} · {escape(model)}</text>',
                      f'<rect x="302" y="{y-14}" width="{w}" height="16" fill="#93c5fd"/>',
                      f'<rect x="{302+w}" y="{y-14}" width="{h}" height="16" fill="#5eead4"/>',
                      f'<text x="737" y="{y}" text-anchor="end">{fr(total)} $</text>',
                      f'<text x="872" y="{y}" text-anchor="end" fill="{color}">{escape(stamp)}</text>'])
    return "\n".join(parts+["</g></svg>", ""])


def comparisons(root: Path) -> tuple[list[str], dict[Path, str]]:
    data = json.loads((root / "data/comparisons.json").read_text())
    def stamp(key: str) -> str:
        value = data["verified"][key]
        return value if value == data["checked"] else value + " · à revérifier"

    lines = ["## Modèles et coûts", "",
             f"Tarifs standard en dollars américains · [Historique](data/releves/) · Contrôle du {data['checked']}. "
             "Entrée et sortie par million de jetons. Cliquez sur un fournisseur pour vérifier son tarif.", "",
             "| Fournisseur | Modèle | Entrée | Sortie | 1 000 requêtes | Vérifié le |", "|---|---|---:|---:|---:|---|"]
    for provider, model, incoming, outgoing in sorted(data["prices"], key=lambda r: cost(*r[2:])):
        lines.append(f"| [{provider}]({data['links'][provider]}) | {model} | {incoming} $ | "
                     f"{outgoing} $ | **{fr(cost(incoming, outgoing))} $** | {stamp(provider)} |")
    lines += ["", "Chaque requête comprend 2 000 jetons en entrée et 500 jetons facturés en sortie. "
              "Simulation en contexte court, hors cache, outils et suppléments. "
              "Comparez ensuite le coût par réponse correcte sur vos propres cas.", "",
              *changes(root, data), "## Capacités des modèles", "",
              "Les graphiques de performance exigent deux évaluations indépendantes de moins de 91 jours, "
              "revérifiées le jour du relevé sur le même protocole. Les scores isolés restent en référence.", ""]
    assets = {root / "assets/comparaison-couts.svg": price_chart(data)}
    lines[2:2] = ["![Coût des modèles par ordre croissant](assets/comparaison-couts.svg)", "",
                  "Les dates en jaune signalent les tarifs à revérifier. Le classement porte uniquement sur le coût.", ""]
    file = root / "data/benchmarks.json"
    registry = json.loads(file.read_text()) if file.exists() else {}
    for key, panel in data["panels"].items():
        title = panel["title"].split(" · ")[0]
        lines.extend([f"### {title}", ""])
        studies = registry.get(key, [])
        rows = consensus(studies, date.fromisoformat(data["checked"]))
        if rows:
            path = f"assets/comparaison-{key}.svg"
            assets[root / path] = chart("mean", dict(title=title + " · Moyenne des scores",
                                                    subtitle=studies[0]["protocol"], rows=rows))
            lines.extend([f"![{title}]({path})", ""])
        else:
            lines.extend(["Classement multi-études en attente de résultats comparables.", ""])
        if key == "adaptation":
            lines.extend(["TinkerBench évalue le couple modèle et agent qui réalise le finetuning. "
                          "Le score combine qualité et coût. Il ne départage pas LoRA et QLoRA.", ""])
        for study in studies:
            lines.extend([f"[{study['lab']}]({study['url']}) · {study['protocol']} · "
                          f"Publié le {study['date']} · Vérifié le {study['checked']}", "",
                          "| Rang | Modèle et outil | Score |", "|---:|---|---:|"])
            for i, (name, value) in enumerate(sorted(study["rows"], key=lambda r: -r[1])):
                if not i or value != last:
                    rank = i+1
                last = value
                lines.append(f"| {rank} | {name} | {fr(value)} |")
            lines.append("")
        lines.extend([f"Référence · [{panel['subtitle']}]({panel['source']}) · {stamp(key)}", "",
                      "<details><summary>Résultats de la source</summary>", "", panel["note"], ""])
        for name, value, extra in sorted(panel["rows"], key=lambda r: -(r[1]+(r[2] if key=="rag" else 0))):
            result = f"{fr(value)} → {fr(value+extra)}" if key=="rag" else f"{fr(value)} {extra}".strip()
            lines.append(f"- {name} — {result}")
        lines.extend(["", "</details>", ""])
        if key == "agi":
            lines.extend(["[Dernières publications sur l’AGI](docs/statistiques.md#veille-agi)", ""])
    return lines, assets
