import json
import re
from collections import Counter
from datetime import datetime, timedelta
from html import escape
from pathlib import Path

from scripts.comparisons import comparisons
from scripts.evidence import build
from scripts.lab_charts import lab_panels
from scripts.models import Article, Story
from scripts.priority import selection
from scripts.trends import TOPICS, trends

THEMES = {
    **TOPICS, "multimodal": "Multimodalité", "security": "Sécurité",
    "research": "Recherche", "ai-product": "Produits IA", "llm-ops": "Exploitation des LLM",
    "infrastructure": "Infrastructure", "business": "Économie", "open-weights": "Poids ouverts",
    "open-data": "Données ouvertes", "robotics": "Robotique", "world-models": "Modèles du monde",
    "society": "Société", "energy": "Énergie",
}
PREUVES = {
    "Official": "Annonce officielle", "Regulator": "Autorité publique",
    "Preprint": "Prépublication", "Research note": "Note de recherche",
    "Case study": "Étude de cas", "Reported": "Presse", "Opinion": "Opinion",
    "Peer reviewed": "Évaluation par les pairs", "Replicated": "Réplication indépendante",
}


def md(value: str) -> str:
    return re.sub(r'([\\`*{}\[\]<>_])', r'\\\1', value.replace("\n", " ")).strip()


def link(article: Article) -> str:
    return f"[{md(article.title)}](<{article.url}>)"


def digest(date: str, stories: list[Story], articles: list[Article], mode: str,
           lang: str, status: dict[str, str]) -> str:
    lookup = {a.id: a for a in articles}
    fr = lang == "fr"
    lines = [f"# AI Engineering Digest — {date}", "", f"> {mode}.",
             "> Based on public sources; source claims are not independently verified.", "",
             "## À retenir aujourd'hui" if fr else "## Key takeaways", ""]
    for story in stories[:3]:
        item = lookup[story.article_ids[0]]
        lines.append("- " + (md(story.why) if story.why else link(item)))
    lines += ["", "## Sélection" if fr else "## Selected stories", ""]
    for story in stories:
        sources = [lookup[i] for i in story.article_ids]
        first = sources[0]
        lines += [f"### {md(first.title)}", "",
                  f"**Source:** {link(first)} — {md(first.source)} ({first.source_type})",
                  f"**Published:** {first.published.date().isoformat()}"]
        for source in sources[1:]:
            lines.append(f"- Related source: {link(source)} — {md(source.source)}")
        if story.summary:
            lines += ["", md(story.summary), "",
                      f"**{'Pourquoi ça compte' if fr else 'Why it matters'}:** {md(story.why)}",
                      f"**Engineering takeaway:** {md(story.takeaway)}",
                      f"**{'À tester' if fr else 'Investigate'}:** {md(story.investigate)}"]
        lines += ["", " ".join(f"`#{tag}`" for tag in first.tags), ""]
    lines += ["## Source coverage", "",
              f"{sum(x.startswith('ok') for x in status.values())}/{len(status)} sources available."]
    return "\n".join(lines) + "\n"


def svg_chart(counts: Counter, title: str) -> str:
    accent = "#cccccc" if "source" in title else "#e0e0e0"
    rows = counts.most_common()
    height = 68 + 32 * max(1, len(rows))
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="780" height="{height}" '
             f'viewBox="0 0 780 {height}" role="img" aria-label="{escape(title)}">',
             f'<rect width="780" height="{height}" rx="14" fill="#090909"/>',
             f'<text x="24" y="34" fill="#fafafa" font-size="18" '
             f'font-family="sans-serif">{escape(title)}</text>']
    peak = max(counts.values(), default=1)
    if not rows:
        parts.append('<text x="24" y="68" fill="#bbbbbb" font-size="14">Aucune donnée</text>')
    for i, (name, value) in enumerate(rows):
        y = 52 + i * 32
        if not i or rows[i-1][1] != value:
            rank = i + 1
        width = 410 * value / peak
        parts += [f'<text x="24" y="{y+17}" fill="#dddddd" font-size="16" '
                  f'font-family="sans-serif">{rank}. {escape(str(name)[:26])}</text>',
                  f'<rect x="295" y="{y+4}" width="{width:.1f}" height="15" rx="4" fill="{accent}"/>',
                  f'<text x="{305+width:.1f}" y="{y+16}" fill="#fafafa" '
                  f'font-size="16">{value}</text>']
    return "\n".join(parts + ["</svg>"]) + "\n"


def highlights(markdown):
    """Read the explicit summary or the first editorial list in an older issue."""
    section = re.search(r"^## +À retenir *$([\s\S]*?)(?=^#{1,6} |\Z)", markdown, re.M | re.I)
    body = section[1] if section else markdown
    for block in re.split(r"\n\s*\n", body):
        items = re.findall(r"^\s*(?:[-*•]|\d+[.)])\s+(.+)$", block, re.M)
        if items:
            return [item.strip() for item in items]
    return []


def edition_summary(digest, brief, stories, supplied=None):
    items = highlights(digest)
    if supplied is not None:
        if not (isinstance(supplied, list) and 1 <= len(supplied) <= 3 and
                all(isinstance(x, str) and x.strip() and "\n" not in x for x in supplied)
                and supplied == items):
            raise ValueError("Résumé différent de la rubrique À retenir")
        return supplied
    return (items or highlights(brief) or [s["title"] for s in stories])[:3]


def dashboard(root: Path, history: list[dict], now: datetime) -> dict[Path, str]:
    cutoff = (now - timedelta(days=29)).date().isoformat()
    recent = [item for item in history if cutoff <= item["date"] <= now.date().isoformat()]
    top, audit = selection(recent, now.date())
    lines = ["| Rang | Article | Source | Niveau de preuve | Date | Note /100 |",
             "|---:|---|---|---|---|---:|"]
    for rank, item in enumerate(top, 1):
        title = md(item["title"]).replace("|", "&#124;")
        note = format(item["priority"], ".1f").replace(".", ",")
        lines.append(f"| {rank} | [{title}](<{item['url']}>) | "
                     f"{md(item['source'])} | {PREUVES.get(item.get('evidence'), 'À vérifier')} | {item['date']} | **{note}** |")
    if not top:
        lines = ["Aucun article sur cette période."]

    paths = sorted(root.glob("digests/*/*/*.md"), reverse=True)[:7]
    issues = [f"[{p.stem}]({p.relative_to(root).as_posix()})" for p in paths]
    brief = [f"**Dernière édition · {issues[0]}**"] if issues else ["Aucune édition publiée."]
    if paths:
        digest = paths[0].read_text()
        checks = root / "data/checks.json"
        log = json.loads(checks.read_text()).get(paths[0].stem, {}) if checks.exists() else {}
        note = root / f"docs/brief-{paths[0].stem}.md"
        bullets = edition_summary(digest, note.read_text() if note.exists() else "",
                                  [], log.get("highlights"))
        if not bullets:
            bullets = log.get("summary_fallback", [])
        if bullets:
            brief.extend(["", *["- " + item for item in bullets[:3]]])
    if len(issues) > 1:
        brief.extend(["", "Éditions précédentes · " + " · ".join(issues[1:])])

    tils = sorted(p for p in root.glob("til/*/*.md") if not p.name.startswith("_"))
    notes = ["[Rédiger une note](til/_TEMPLATE.md) · Aucune note personnelle publiée pour le moment."]
    if tils:
        notes = []
        for theme in sorted({p.parent.name for p in tils}):
            notes.extend([f"### {THEMES.get(theme, theme)}", ""])
            for path in tils:
                if path.parent.name == theme:
                    heading = re.search(r"^# (.+)$", path.read_text(), re.M)
                    label = heading[1] if heading else path.stem.replace("-", " ")
                    notes.append(f"- [{md(label)}]({path.relative_to(root).as_posix()})")
            notes.append("")
        notes.append("![Notes par thème](assets/learning.svg)")

    reports = [p for p in root.glob("docs/brief-*.md") if paths and p.stem == "brief-" + paths[0].stem]
    links = []
    for label, files in [("Synthèse", reports), ("Bulletin technique", paths),
                         ("Analyse approfondie", sorted(root.glob("docs/radar-*.md"), reverse=True))]:
        if files:
            doc = files[0]
            minutes = max(1, (len(doc.read_text().split()) + 199) // 200)
            links.append(f"[{label}]({doc.relative_to(root).as_posix()}) · ~{minutes} min")
    panels, assets = comparisons(root)
    labs, charts = lab_panels(root)
    evidence = Counter(PREUVES[i["evidence"]] for i in recent)
    agi = sorted((i for i in recent if "agi" in i["tags"]), key=lambda i: i["date"], reverse=True)
    coverage = [
        "# Tendances et couverture", "", f"Du {cutoff} au {now.date().isoformat()} · {len(recent)} articles",
        "", "## Nature des publications", "", "| Catégorie | Nombre | Part |", "|---|---:|---:|",
        *[f"| {name} | {n} | {100*n/len(recent):.1f} % |".replace(".", ",")
          for name, n in evidence.most_common()], "",
        "## Veille AGI", "",
        *[f"- {i['date']} · [{md(i['title'])}](<{i['url']}>) · {md(i['source'])}" for i in agi[:5]],
        "", "## Quatre semaines glissantes", "",
        "Les archives sont partielles. Un tiret indique une semaine sans données. "
        "Un zéro signale une catégorie absente de la sélection.", "",
        "![Répartition hebdomadaire](../assets/trends.svg)", "",
        "[Effectifs et proportions](trends.md) · [Historique CSV](../data/trends.csv)", "",
        "## Sources et thèmes", "", "Un article peut couvrir plusieurs thèmes.", "",
        "![Sources](../assets/providers.svg)", "", "![Thèmes](../assets/topics.svg)", "",
    ]
    body = "\n".join([
        "## Bulletins", "", *brief, "",
        " &nbsp; / &nbsp; ".join(links), "", *panels, *labs,
        "## Top 10", "",
        "Priorité de lecture sur 30 jours · Deux articles maximum par groupe de sources. "
        "[Détail des notes](docs/ranking.md) · [Méthode](docs/methodology.md)", "",
        *lines, "", "[Tendances et couverture](docs/statistiques.md) · "
        "[Archives](digests/) · [Méthode de veille](docs/daily.md)", "",
        "## Couverture de la veille", "",
        "Les graphiques comptent les articles retenus par thème et par source. "
        "Ils ne mesurent ni la performance ni la popularité des modèles.", "",
        "![Couverture sur quatre semaines glissantes](assets/trends.svg)", "",
        "<details><summary>Classements par thème et par source sur 30 jours</summary>", "",
        "![Thèmes](assets/topics.svg)", "", "![Sources](assets/providers.svg)", "", "</details>", "",
        *(["## Notes TIL", "", *notes, ""] if tils else [])
    ])
    readme = (root / "README.md").read_text()
    readme = re.sub(r"<!-- GENERATED:START -->.*?<!-- GENERATED:END -->",
                   lambda _: "<!-- GENERATED:START -->\n\n" + body + "\n<!-- GENERATED:END -->",
                   readme, flags=re.S)
    return {
        **assets, **charts,
        root / "docs/statistiques.md": "\n".join(coverage),
        **build(root, history),
        **trends(root, history, now.date()),
        root / "docs/ranking.md": audit,
        root / "README.md": readme,
        root / "assets/providers.svg": svg_chart(Counter(i["source"] for i in recent),
                                                  "Articles par source · 30 jours"),
        root / "assets/topics.svg": svg_chart(Counter(THEMES.get(t, t) for i in recent for t in i["tags"]),
                                               "Thèmes abordés · 30 jours"),
        root / "assets/learning.svg": svg_chart(Counter(THEMES.get(p.parent.name, p.parent.name) for p in tils),
                                                 "Notes personnelles par thème"),
    }
