import re
from collections import Counter
from datetime import datetime, timedelta
from html import escape
from pathlib import Path

from scripts.evidence import build
from scripts.priority import selection
from scripts.trends import trends
from scripts.models import Article, Story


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
    accent = "#58d6bd" if "source" in title else "#91baff"
    rows = counts.most_common()
    height = 68 + 32 * max(1, len(rows))
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="780" height="{height}" '
             f'viewBox="0 0 780 {height}" role="img" aria-label="{escape(title)}">',
             f'<rect width="780" height="{height}" rx="14" fill="#101820"/>',
             f'<text x="24" y="34" fill="#f3f5f7" font-size="18" '
             f'font-family="sans-serif">{escape(title)}</text>']
    peak = max(counts.values(), default=1)
    if not rows:
        parts.append('<text x="24" y="68" fill="#aab5c4" font-size="14">No data yet</text>')
    for i, (name, value) in enumerate(rows):
        y = 52 + i * 32
        width = 410 * value / peak
        parts += [f'<text x="24" y="{y+17}" fill="#dbe4ed" font-size="16" '
                  f'font-family="sans-serif">{escape(str(name)[:26])}</text>',
                  f'<rect x="295" y="{y+4}" width="{width:.1f}" height="15" rx="4" fill="{accent}"/>',
                  f'<text x="{305+width:.1f}" y="{y+16}" fill="#f3f5f7" '
                  f'font-size="16">{value}</text>']
    return "\n".join(parts + ["</svg>"]) + "\n"


def dashboard(root: Path, history: list[dict], now: datetime) -> dict[Path, str]:
    cutoff = (now - timedelta(days=29)).date().isoformat()
    recent = [item for item in history if cutoff <= item["date"] <= now.date().isoformat()]
    top, audit = selection(recent, now.date())
    lines = ["| Rank | Article | Source | Evidence | Date | Score /100 |",
             "|---:|---|---|---|---|---:|"]
    for rank, item in enumerate(top, 1):
        title = md(item["title"]).replace("|", "&#124;")
        lines.append(f"| {rank} | [{title}](<{item['url']}>) | "
                     f"{md(item['source'])} | {item.get('evidence','Pending')} | {item['date']} | **{item['priority']:.1f}** |")
    if not top:
        lines = ["No stories in this window."]

    paths = sorted(root.glob("digests/*/*/*.md"), reverse=True)[:7]
    issues = [f"[{p.stem}]({p.relative_to(root).as_posix()})" for p in paths]
    brief = [f"**Latest edition · {issues[0]}**"] if issues else ["No editions yet."]
    if paths:
        headings = re.findall(r"^#{2,3} (\[.*?\]\(https?://.*?\))$",
                              paths[0].read_text(), re.M)
        brief.extend(["", *[f"- {heading}" for heading in headings[:3]]])
    if len(issues) > 1:
        brief.extend(["", "Earlier editions · " + " · ".join(issues[1:])])

    tils = sorted(p for p in root.glob("til/*/*.md") if not p.name.startswith("_"))
    notes = ["[Write a note](til/_TEMPLATE.md) · No personal notes published yet."]
    if tils:
        notes = []
        for theme in sorted({p.parent.name for p in tils}):
            notes.extend([f"### {theme}", ""])
            for path in tils:
                if path.parent.name == theme:
                    heading = re.search(r"^# (.+)$", path.read_text(), re.M)
                    label = heading[1] if heading else path.stem.replace("-", " ")
                    notes.append(f"- [{md(label)}]({path.relative_to(root).as_posix()})")
            notes.append("")
        notes.append("![Notes by topic](assets/learning.svg)")

    sources = Counter(i["source"] for i in recent)
    tags = Counter(t for i in recent for t in i["tags"])
    agi = sorted((i for i in recent if "agi" in i["tags"]), key=lambda i: i["date"], reverse=True)
    watch = [f"- {i['date']} · [{md(i['title'])}](<{i['url']}>) · {md(i['source'])}" for i in agi[:5]]
    reports = sorted(root.glob("docs/brief-*.md"), reverse=True)
    links = []
    for label, files in [("Executive brief", reports), ("Engineering digest", paths),
                         ("Deep dive", sorted(root.glob("docs/radar-*.md"), reverse=True))]:
        if files:
            doc = files[0]
            minutes = max(1, (len(doc.read_text().split()) + 199) // 200)
            links.append(f"[{label}]({doc.relative_to(root).as_posix()}) · ~{minutes} min")
    papers = sum(x.get("evidence") in {"Preprint", "Peer reviewed"} for x in recent)
    labs = sum(1 for path in root.glob("experiments/*/README.md") if path.is_file())
    body = "\n".join([
        f"**Latest issue** · {paths[0].stem if paths else 'Pending'}  ·  "
        f"**{len(recent)}** stories  ·  **{len(sources)}** sources  ·  **{len(tags)}** topics",
        "", " &nbsp; / &nbsp; ".join(links), "",
        "## Briefings", "", *brief, "",
        "[Archive](digests/) · [Research protocol](docs/daily.md)", "",
        "## Top 10", "",
        "30 days · Up to two stories per source group. [Score breakdown](docs/ranking.md) · [Ranking method](docs/methodology.md)", "",
        *lines, "", "## AGI Watch", "",
        "[How to interpret these results](docs/agi.md) · Latest evidence from the 30-day sample", "",
        *(watch or ["No qualifying studies in the current sample."]), "",
        "## Trends", "",
        "Four rolling weeks by publication date. Counts reflect a partial archive. "
        "A dash marks an empty sample. A zero means no match in that sample.", "",
        "![Weekly topic and source counts](assets/trends.svg)", "",
        "[Counts and shares](docs/trends.md) · [Full history CSV](data/trends.csv)", "",
        "## Coverage", "",
        f"**{papers} papers** · **{len(tils)} personal notes** · **{labs} experiment folders** · Story window "
        f"from {cutoff} to {now.date().isoformat()}", "",
        "This sample reflects editorial coverage. A story may have several topics.", "",
        "![Stories by source](assets/providers.svg)", "",
        "![Stories by topic](assets/topics.svg)", "",
        "## Today I Learned", "", *notes, ""
    ])
    readme = (root / "README.md").read_text()
    readme = re.sub(r"<!-- GENERATED:START -->.*?<!-- GENERATED:END -->",
                   lambda _: "<!-- GENERATED:START -->\n\n" + body + "\n<!-- GENERATED:END -->",
                   readme, flags=re.S)
    return {
        **build(root, history),
        **trends(root, history, now.date()),
        root / "docs/ranking.md": audit,
        root / "README.md": readme,
        root / "assets/providers.svg": svg_chart(Counter(i["source"] for i in recent),
                                                  "Published stories by source · 30 days"),
        root / "assets/topics.svg": svg_chart(Counter(t for i in recent for t in i["tags"]),
                                               "Topics covered · 30 days"),
        root / "assets/learning.svg": svg_chart(Counter(p.parent.name for p in tils),
                                                 "Personal notes by topic"),
    }
