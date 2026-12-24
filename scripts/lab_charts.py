"""Graphiques des essais locaux. Les classements externes restent indépendants."""

import json
from html import escape
from pathlib import Path

SEARCH = "001-hybrid-retrieval"
CHUNKS = "002-chunking-strategies"


def decimal(value: float, digits: int = 1) -> str:
    return f"{value:.{digits}f}".replace(".", ",")


def chart(data: dict, *, search: bool) -> str:
    k = data["k"]
    name = "Recherche documentaire" if search else "Découpage des passages"
    title = f"{data['lab']}  ·  {name}"
    headers = (
        [f"Rappel @{k}", "MRR", "nDCG"] if search
        else [f"Extraits complets @{k}", "Passages", "Termes"]
    )
    summary = (
        f"Part des documents attendus parmi les {k} premiers résultats."
        if search else f"Part des extraits retrouvés en entier dans les {k} premiers passages."
    )
    height = 121 + 42 * len(data["rows"])
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="840" height="{height}" '
        f'viewBox="0 0 840 {height}" role="img" aria-labelledby="title desc" '
        'font-family="Arial,sans-serif">',
        f'<title id="title">{escape(title)}</title><desc id="desc">{escape(summary)}</desc>',
        f'<rect width="840" height="{height}" rx="16" fill="#090909"/>',
    ]

    def label(x, y, value, size=16, muted=False, anchor="start"):
        color = "#bcbcbc" if muted else "#fafafa"
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
                   f'text-anchor="{anchor}">{escape(str(value))}</text>')

    label(24, 35, title, 22)
    label(24, 61, summary, 16, True)
    label(24, 98, "Méthode", 15, True)
    for x, header in zip([580, 697, 812], headers, strict=True):
        label(x, 98, header, 15, True, "end")
    for i, row in enumerate(data["rows"]):
        y = 134 + i * 42
        ratio = row["recall" if search else "coverage"]
        if not 0 <= ratio <= 1:
            raise ValueError("Mesure hors limites")
        label(24, y, row["label"])
        for width, color in [(260, "#333333"), (260 * ratio, "#dfdfdf")]:
            svg.append(f'<rect x="244" y="{y - 13}" width="{width:.2f}" height="14" '
                       f'rx="3" fill="{color}"/>')
        label(580, y, decimal(100 * ratio, 2) + " %", anchor="end")
        right = ([decimal(row[m], 3) for m in ("mrr", "ndcg")] if search
                 else [row["chunks"], f"{row['tokens']:,}".replace(",", " ")])
        for x, value in zip([697, 812], right, strict=True):
            label(x, y, value, anchor="end")
    return "\n".join([*svg, "</svg>", ""])


def lab_panels(root: Path) -> tuple[list[str], dict[Path, str]]:
    def read(directory):
        return json.loads((root / "experiments" / directory / "results/metrics.json").read_text())

    search, chunks = read(SEARCH), read(CHUNKS)
    if any(search[key] != chunks[key] for key in ("documents", "queries", "k", "snapshot", "evidence_count")):
        raise ValueError("Les deux laboratoires doivent partager le même protocole de test")
    methods = {row["id"]: row for row in search["rows"]}
    lexical, rerank = methods["bm25"], methods["rerank"]
    windows = {row["id"]: row for row in chunks["rows"]}
    fixed, overlap = windows["fixed"], windows["overlap"]
    recall = decimal(100 * lexical["recall"], 2)
    fusion = decimal(100 * methods["rrf"]["recall"], 2)
    other = decimal(100 * rerank["recall"], 2)
    delta = decimal(100 * (overlap["tokens"] / fixed["tokens"] - 1))
    a, b = (decimal(100 * row["coverage"], 2) for row in [fixed, overlap])
    k = search["k"]
    lines = [
        "## Applied AI Lab", "",
        f"Peut-on retrouver les sources qui répondent à une question sur l’actualité IA ? "
        f"Les deux expériences utilisent **{search['documents']} notices des bulletins de veille**, "
        f"{search['queries']} questions annotées et {search['evidence_count']} extraits justificatifs. "
        f"Le corpus est figé au {search['snapshot']} pour pouvoir reproduire les comparaisons.", "",
        "[Consulter les sources](experiments/corpus.json) · "
        "[Questions et extraits](experiments/questions.json) · [Reproduire les mesures](experiments/README.md)", "",
        f"### [LAB-01 · La recherche hybride améliore-t-elle le classement ?](experiments/{SEARCH}/)", "",
        f"![Rappel à {k} de BM25 et de la fusion réordonnée · {recall} % et {other} %]"
        "(assets/lab-01.svg)", "",
        f"Parmi les {k} premiers résultats, BM25 atteint **{recall} %** de rappel "
        f"contre **{fusion} %** pour la fusion seule et **{other} %** après réordonnancement. "
        "Le MRR favorise un premier résultat "
        "pertinent haut placé. Le nDCG tient compte du rang de tous les documents pertinents.", "",
        f"### [LAB-02 · Que gagne-t-on à faire chevaucher les passages ?](experiments/{CHUNKS}/)", "",
        f"![Couverture des extraits avec et sans chevauchement · {b} % et {a} %]"
        "(assets/lab-02.svg)", "",
        f"Le chevauchement fait passer la couverture de **{a} % à {b} %** "
        f"avec **{delta} %** de termes supplémentaires à indexer. "
        "Ce volume inclut les répétitions. Les extraits sont comparés aux textes archivés.", "",
    ]
    return lines, {
        root / "assets/lab-01.svg": chart(search, search=True),
        root / "assets/lab-02.svg": chart(chunks, search=False),
    }
