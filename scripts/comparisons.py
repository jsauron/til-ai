"""Render independently sourced, dated comparisons for the French README."""
import json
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
    for i, (name, value, extra) in enumerate(panel["rows"]):
        y = 101 + i * 37
        label(24, y, name)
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
              "Chaque graphique répond à une question distincte. Les barres vont de 0 à 100. "
              "Les résultats proviennent des sources citées et n’ont pas été reproduits ici.", ""]
    assets = {}
    for key, panel in data["panels"].items():
        path = f"assets/comparaison-{key}.svg"
        assets[root / path] = chart(key, panel)
        lines += [f"### {panel['title'].split(' · ')[0]}", "", f"Vérifié le {stamp(key)}", "", f"![{panel['title']}]({path})", "",
                  f"{panel['note']} [Protocole et résultats]({panel['source']})", ""]
        if key == "agi":
            lines.extend(["[Dernières publications sur l’AGI](docs/statistiques.md#veille-agi)", ""])
    return lines, assets
