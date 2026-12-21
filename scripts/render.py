import re
from collections import Counter
from datetime import datetime, timedelta
from html import escape
from pathlib import Path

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
    rows = counts.most_common(12)
    height = 68 + 32 * max(1, len(rows))
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="780" height="{height}" '
             f'viewBox="0 0 780 {height}" role="img" aria-label="{escape(title)}">',
             f'<rect width="780" height="{height}" rx="14" fill="#101722"/>',
             f'<text x="24" y="34" fill="#f3f5f7" font-size="18" '
             f'font-family="sans-serif">{escape(title)}</text>']
    peak = max(counts.values(), default=1)
    if not rows:
        parts.append('<text x="24" y="68" fill="#aab5c4" font-size="14">No data yet</text>')
    for i, (name, value) in enumerate(rows):
        y = 52 + i * 32
        width = 410 * value / peak
        parts += [f'<text x="24" y="{y+17}" fill="#dbe4ed" font-size="13" '
                  f'font-family="sans-serif">{escape(str(name)[:35])}</text>',
                  f'<rect x="295" y="{y}" width="{width:.1f}" height="22" rx="4" fill="#60a5fa"/>',
                  f'<text x="{305+width:.1f}" y="{y+16}" fill="#f3f5f7" '
                  f'font-size="13">{value}</text>']
    return "\n".join(parts + ["</svg>"]) + "\n"


def dashboard(root: Path, history: list[dict], now: datetime) -> dict[Path, str]:
    cutoff = (now - timedelta(days=29)).date().isoformat()
    recent = [item for item in history if item["date"] >= cutoff]
    top = sorted(recent, key=lambda x: (
        -(x["score"] - 2 * (now.date() - datetime.fromisoformat(x["date"]).date()).days),
        x["url"]
    ))[:10]
    lines = ["| Date | Article | Source | Editorial score |",
             "|---|---|---|---:|"]
    for item in top:
        lines.append(f"| {item['date']} | [{md(item['title'])}](<{item['url']}>) | "
                     f"{md(item['source'])} | {item['score']} |")
    if not top:
        lines = ["No published stories yet."]
    digest_paths = sorted(root.glob("digests/*/*/*.md"), reverse=True)[:7]
    index = [f"- [{path.stem}]({path.relative_to(root).as_posix()})" for path in digest_paths]
    tils = sorted(root.glob("til/*/*.md"))
    til_index = [f"- [{path.stem.replace('-', ' ')}]({path.relative_to(root).as_posix()}) "
                 f"· {path.parent.name}" for path in tils if not path.name.startswith("_")]
    body = "\n".join([
        "## Global AI Top 10", "",
        "Selected over 30 days. Ranking subtracts two points per day of age from the editorial score shown below.",
        "", *lines, "", "## AI landscape activity (30 days)", "",
        "![Story coverage by source](assets/providers.svg)",
        "![Topics covered](assets/topics.svg)", "",
        "Counts represent sampled published stories, not provider performance.",
        "", "## Latest seven digests", "", *(index or ["No digests yet."]),
        "", "## Today I Learned", "", *(til_index or ["No personal notes yet."]),
        "", "![Personal TILs by topic](assets/learning.svg)", ""
    ])
    readme = (root / "README.md").read_text()
    readme = re.sub(r"<!-- GENERATED:START -->.*?<!-- GENERATED:END -->",
                   lambda _: "<!-- GENERATED:START -->\n\n" + body + "\n<!-- GENERATED:END -->",
                   readme, flags=re.S)
    return {
        root / "README.md": readme,
        root / "assets/providers.svg": svg_chart(Counter(i["source"] for i in recent),
                                                  "Published stories by source · 30 days"),
        root / "assets/topics.svg": svg_chart(Counter(t for i in recent for t in i["tags"]),
                                               "Topics covered · 30 days"),
        root / "assets/learning.svg": svg_chart(Counter(p.parent.name for p in tils),
                                                 "Personal notes by topic"),
    }
