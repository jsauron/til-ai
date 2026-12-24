"""Render independently sourced, dated comparisons for the French README."""
import json
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

from scripts.benchmark_review import PUBLISHED, validate_pair


def fr(value: float) -> str:
    return f"{value:.1f}".replace(".", ",")


def cost(incoming: float, outgoing: float) -> float:
    return 2 * incoming + 0.5 * outgoing


def chart(key: str, panel: dict) -> str:
    height = 105 + 37 * len(panel["rows"])
    title = escape(panel["title"])
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 {height}" '
             f'width="840" height="{height}" role="img" aria-label="{title}">',
             '<rect width="100%" height="100%" rx="16" fill="#090909"/>']

    def label(x: int, y: int, value: str, size: int = 16, color: str = "#fafafa") -> None:
        parts.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" '
                     f'font-size="{size}" fill="{color}">{escape(value)}</text>')

    label(24, 35, panel["title"], 22)
    label(24, 62, panel["subtitle"], 14 if len(panel["subtitle"]) > 85 else 16, "#bcbcbc")
    def score(row):
        return round(row[1] + (row[2] if key == "rag" else 0), 8)

    rows = sorted(panel["rows"], key=score, reverse=not panel.get("lower_is_better"))
    for i, (name, value, extra) in enumerate(rows):
        if not i or score(rows[i]) != score(rows[i-1]):
            rank = i + 1
        y = 101 + i * 37
        label(12, y, f"{rank}.", 13, "#e0e0e0")
        label(39, y, name, 12 if len(name) > 30 else 14)
        gain = extra if key == "rag" else 0
        if not 0 <= value <= value + gain <= panel.get("scale", 100):
            raise ValueError(name)
        scale = 350 / panel.get("scale", 100)
        for start, width, color in [(0, panel.get("scale", 100), "#333333"), (0, value, "#999999"),
                                    (value, gain, "#ffffff")]:
            parts.append(f'<rect x="{285 + start*scale}" y="{y-13}" width="{width*scale}" '
                         f'height="14" rx="3" fill="{color}"/>')
        if key == "rag":
            label(650, y, f"{fr(value)} → {fr(value + gain)}")
            label(757, y, f"+{fr(gain)}", 15, "#ffffff")
        else:
            label(650, y, fr(value))
            label(713, y, extra, 15, "#ffffff")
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


MARKERS = {"Consolidé": "🟢", "Indicatif": "🟡", "Historique": "⚪"}


def status(checked, day, published=None, *, live=False):
    verified = date.fromisoformat(checked)
    if verified > day:
        raise ValueError("Contrôle postérieur au relevé")
    if verified != day:
        return "Historique"
    if live or (published and 0 <= (day - date.fromisoformat(published)).days <= 90):
        return "Indicatif"
    return "Historique"


def consensus(studies, day):
    current = []
    labs, hosts, protocols = set(), set(), set()
    for study in studies:
        published = date.fromisoformat(study["date"])
        checked = date.fromisoformat(study["checked"])
        if not published <= checked <= day:
            raise ValueError("Dates de benchmark incohérentes")
        host = urlsplit(study["url"]).hostname
        if not host or not study["url"].startswith("https://"):
            raise ValueError("Source invalide")
        host = host.removeprefix("www.")
        lab = study["lab"].strip().casefold()
        scores = dict(study["rows"])
        is_time = study.get("unit") == " min"
        if len(scores) != len(study["rows"]) or not all(
                (0 < v < float("inf") if is_time else 0 <= v <= 100) for v in scores.values()):
            raise ValueError("Série invalide")
        if study.get("live") or (day - published).days > 90 or checked != day or not lab or lab in labs or host in hosts:
            continue
        labs.add(lab)
        hosts.add(host)
        protocols.add(study["protocol"])
        current.append(scores)
    if len(current) < 2 or len(protocols) != 1:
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
             '<rect width="100%" height="100%" rx="16" fill="#090909"/>',
             '<g font-family="Arial,sans-serif" fill="#f4f4f4" font-size="16">',
             '<text x="24" y="34" font-size="22" font-weight="bold">Coût de 1 000 requêtes · USD</text>',
             '<text x="24" y="62" fill="#909090">Entrée · 2 000 jetons</text>',
             '<text x="220" y="62" fill="#fafafa">Sortie · 500 jetons</text>',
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
        color = "#ffffff" if stamp != data["checked"] else "#bcbcbc"
        parts.extend([f'<text x="24" y="{y}">{rank}. {escape(provider)} · {escape(model)}</text>',
                      f'<rect x="302" y="{y-14}" width="{w}" height="16" fill="#909090"/>',
                      f'<rect x="{302+w}" y="{y-14}" width="{h}" height="16" fill="#fafafa"/>',
                      f'<text x="737" y="{y}" text-anchor="end">{fr(total)} $</text>',
                      f'<text x="872" y="{y}" text-anchor="end" fill="{color}">{escape(stamp)}</text>'])
    return "\n".join(parts+["</g></svg>", ""])


def comparisons(root: Path) -> tuple[list[str], dict[Path, str]]:
    data = json.loads((root / "data/comparisons.json").read_text())
    def stamp(key: str) -> str:
        value = data["verified"][key]
        return value if value == data["checked"] else value + " · à revérifier"

    lines = ["## Modèles et coûts", "",
             f"Tarifs standard en dollars américains · [Historique](data/releves/) · Relevé du {data['checked']}. "
             "Entrée et sortie par million de jetons. Cliquez sur un fournisseur pour vérifier son tarif.", "",
             "| Fournisseur | Modèle | Entrée | Sortie | 1 000 requêtes | Vérifié le |", "|---|---|---:|---:|---:|---|"]
    for provider, model, incoming, outgoing in sorted(data["prices"], key=lambda r: cost(*r[2:])):
        lines.append(f"| [{provider}]({data['links'][provider]}) | {model} | {incoming} $ | "
                     f"{outgoing} $ | **{fr(cost(incoming, outgoing))} $** | {stamp(provider)} |")
    lines += ["", "Chaque requête comprend 2 000 jetons en entrée et 500 jetons facturés en sortie. "
              "Simulation en contexte court, hors cache, outils et suppléments. "
              "Comparez ensuite le coût par réponse correcte sur vos propres cas.", "",
              *changes(root, data), "## Capacités des modèles", "",
              ]
    assets = {root / "assets/comparaison-couts.svg": price_chart(data)}
    lines[2:2] = ["![Coût des modèles par ordre croissant](assets/comparaison-couts.svg)", "",
                  "Le tableau signale les tarifs « à revérifier ». Le classement porte uniquement sur le coût.", ""]
    file = root / "data/benchmarks.json"
    registry = json.loads(file.read_text()) if file.exists() else {}
    validate_pair(registry)
    day = date.fromisoformat(data["checked"])
    summary = ["## Classements IA", "",
               "Chaque ligne compare les candidats d’un même test. Les ex æquo partagent leur rang. "
               "Un tiret indique un rang sans candidat. Les liens ouvrent les graphiques et les sources.", "",
               "| Domaine | 1er | 2e | 3e | Statut · contrôle | Résultats |",
               "|---|---|---|---|---|---|"]
    historical = []
    history = sorted(p for p in (root / "data/releves").glob("????-??-??.json") if p.stem < data["checked"])
    old = json.loads(history[-1].read_text()) if history else {}

    def show(key, title, panel, level, checked, kind="", delta=None, *, when="", unit="", archive=False):
        path = f"assets/comparaison-{key}.svg"
        assets[root / path] = chart(kind, panel)
        if archive:
            lines.extend([f"Dernier contrôle le {checked}", "", f"![{panel['title']}]({path})", ""])
            return
        lines.extend([f"{MARKERS[level]} **{level}** · Dernier contrôle le {checked}", "",
                      f"![{panel['title']}]({path})", ""])
        scores = {}
        for name, value, extra in panel["rows"]:
            score = round(value + (extra if kind == "rag" else 0), 8)
            scores.setdefault(score, []).append(name)
        podium = []
        for score in sorted(scores, reverse=not panel.get("lower_is_better")):
            if len(podium) >= 3:
                break
            names = scores[score]
            suffix = unit
            change = delta.get(names[0]) if delta and len(names) == 1 else None
            movement = f" ({change:+.1f})".replace(".", ",") if change else ""
            podium.append(f"{' / '.join(names)} **{fr(score)}{suffix}**{movement}")
            podium.extend(["—"] * (len(names) - 1))
        cells = " | ".join((podium + ["—"] * 3)[:3])
        anchor = title.lower().replace(" ", "-")
        target = historical if level == "Historique" else summary
        target.append(f"| [{title}](#{anchor}) | {cells} | {MARKERS[level]} {level} · {checked} | {when or 'Date inconnue'} |")

    for key in dict.fromkeys([*data["panels"], *registry]):
        # The original LoRA and MMLU-Pro panels remain available as archived graphs.
        panel = data["panels"].get("adaptation" if key == "lora" else key)
        if key == "adaptation" and registry.get("lora"):
            panel = None
        studies = sorted(registry.get(key, []), key=lambda s: s["date"], reverse=True)
        if not panel and not studies:
            continue
        title = (panel["title"].split(" · ")[0] if panel else studies[0].get("title", "Finetuning"))
        if key == "lora":
            title = "LoRA et entraînement complet"
        lines.extend([f"### {title}", ""])
        if studies and key == "adaptation":
            lines.extend(["TinkerBench compare des couples modèle-agent selon la qualité et le coût de l’entraînement.", ""])
        if studies:
            latest = studies[0]
            protocol = latest["protocol"]
            same_test = [s for s in studies if s["protocol"] == protocol]
            rows = consensus(same_test, day)
            unit = latest.get("unit", "×" if key == "speed" else "")
            level = status(latest["checked"], day, latest["date"], live=latest.get("live", False))
            stamp = latest["checked"]
            when = "En ligne" if latest.get("live") else latest["date"]
            if rows:
                level, stamp, when = "Consolidé", str(day), "Études récentes"
                if unit:
                    rows = [(name, value, unit.strip() + " · " + count) for name, value, count in rows]
                figure_title = title + " · Moyenne des scores"
                filename = key + "-moyenne"
            else:
                rows = [(n, v, unit.strip()) for n, v in latest["rows"]]
                figure_title = title + " · " + latest["lab"]
                filename = key + "-etude"
            scale = max(1, max(v for _, v, _ in rows)) if key == "speed" else 100
            show(filename, title, dict(title=figure_title, subtitle=protocol, rows=rows, scale=scale,
                 lower_is_better=latest.get("lower_is_better", False)), level, stamp, when=when, unit=unit)
        for i, study in enumerate(studies):
            unit = study.get("unit", "×" if key == "speed" else "")
            date_label = "Relevé en ligne le" if study.get("live") else "Publié le"
            if i:
                lines.extend(["<details><summary>Autre relevé · " + study["protocol"] + "</summary>", ""])
            lines.extend([f"[{study['lab']}]({study['url']}) · {study['protocol']} · "
                          f"{date_label} {study['date']} · Vérifié le {study['checked']}", ""])
            if study.get("note"):
                lines.extend([study["note"], ""])
            if not i:
                lines.extend(["<details><summary>Scores de l’étude</summary>", ""])
            lines.extend(["| Rang | Candidat | Score |", "|---:|---|---:|"])
            last = None
            for j, (name, value) in enumerate(sorted(study["rows"], key=lambda r: r[1],
                                                    reverse=not study.get("lower_is_better"))):
                if not j or value != last:
                    rank = j + 1
                last = value
                lines.append(f"| {rank} | {name} | {fr(value)}{unit} |")
            lines.extend(["", "</details>", ""])
        if not panel:
            continue
        archive = bool(studies) and key in ("llm", "lora")
        if archive:
            lines.extend([f"<details><summary>Référence antérieure · {panel['title']}</summary>", ""])
            if key == "lora":
                key = "adaptation"
        elif key == "adaptation":
            title = "LoRA et entraînement complet"
            lines.extend([f"### {title}", ""])
        previous = old.get("panels", {}).get(key)
        delta = {}
        if previous and all(previous[k] == panel[k] for k in ("source", "subtitle")):
            before = {n: v + (x if key == "rag" else 0) for n, v, x in previous["rows"]}
            delta = {n: round(v + (x if key == "rag" else 0) - before[n], 1)
                     for n, v, x in panel["rows"] if n in before}
        published = panel.get("published") or PUBLISHED.get(panel["source"])
        level = status(data["verified"][key], day, published,
                       live=panel["source"] == "https://arcprize.org/leaderboard")
        show(key, title, panel, level, data["verified"][key], key, delta,
             when=published or ("En ligne" if panel["source"] == "https://arcprize.org/leaderboard" else ""),
             archive=archive)
        version = f" · Version du {published}" if published else ""
        lines.extend([f"[{panel['subtitle']}]({panel['source']}){version}", "",
                      panel["note"], "", "<details><summary>Résultats de la source</summary>", ""])
        for name, value, extra in sorted(panel["rows"], key=lambda r: -(r[1]+(r[2] if key=="rag" else 0))):
            result = f"{fr(value)} → {fr(value+extra)}" if key=="rag" else fr(value) + (f" · {extra}" if extra else "")
            lines.append(f"- {name} — {result}")
        lines.extend(["", "</details>", ""])
        if archive:
            lines.extend(["</details>", ""])
        if key == "agi":
            lines.extend(["[Dernières publications sur l’AGI](docs/statistiques.md#veille-agi)", ""])
    prices = sorted(data["prices"], key=lambda r: cost(*r[2:]))
    places = []
    for amount in sorted({cost(a, b) for _, _, a, b in prices}):
        tied = [model for _, model, a, b in prices if cost(a, b) == amount]
        places.extend([f"{' / '.join(tied)} **{fr(amount)} $**"] + ["—"] * (len(tied) - 1))
    cells = " | ".join((places + ["—"] * 3)[:3])
    verified = {data["verified"][p] for p, *_ in prices}
    review = "Tarifs à jour" if verified == {str(day)} else "Tarifs à revérifier"
    summary.append(f"| [Coût de 1 000 requêtes](#modèles-et-coûts) | {cells} | 🔢 Simulation · {day} | {review} |")
    if historical:
        summary.extend(["", "<details><summary>Références historiques ou à revérifier</summary>", "",
                        *summary[4:6], *historical, "", "</details>"])
    counts = {level: sum(f"| {marker} {level} · " in line for line in summary)
              for level, marker in MARKERS.items()}
    summary.extend(["", f"**Lecture du relevé du {day}**", "",
                    f"- 🟢 **Consolidé** ({counts['Consolidé']}) · Moyenne d’au moins deux études indépendantes de 90 jours maximum, contrôlées le jour du relevé, avec le même protocole et au moins deux candidats communs.",
                    f"- 🟡 **Indicatif** ({counts['Indicatif']}) · Une étude de 90 jours maximum ou un classement en ligne contrôlé le jour du relevé.",
                    f"- ⚪ **Historique** ({counts['Historique']}) · Étude de plus de 90 jours, date de publication inconnue ou dernier contrôle antérieur au relevé.",
                    "- 🔢 **Simulation** · Coût calculé à la date du relevé. Le tableau des tarifs précise le dernier contrôle de chaque fournisseur.", "",
                    "« Résultats » indique la publication de l’étude ou un relevé en ligne. Le contrôle date la vérification de la source. [Méthode et périmètres](docs/daily.md#classements-et-protocoles).", ""])
    if history and any(" (+" in line or " (-" in line for line in summary):
        summary.extend([f"Les variations entre parenthèses indiquent les écarts non nuls depuis le [relevé du {history[-1].stem}](data/releves/{history[-1].name}) pour les tests suivis à protocole identique.", ""])
    return summary + lines, assets
