"""Weekly publication cohorts, computed from the archive without network access."""
import csv
from collections import Counter
from datetime import date, timedelta
from html import escape
from io import StringIO
from pathlib import Path

TOPICS = {
    "agi": "AGI", "evals": "Évaluations", "agents": "Agents",
    "ai-coding": "Outils de programmation", "llms": "LLM", "rag": "RAG",
    "fine-tuning": "Finetuning", "inference": "Inférence", "governance": "Gouvernance",
}


def cohorts(history: list[dict], today: date) -> list[Counter]:
    weeks: list[Counter] = [Counter() for _ in range(4)]
    for item in history:
        age = (today - date.fromisoformat(item["date"])).days
        if age < 0:
            continue
        index = age // 7
        while len(weeks) <= index:
            weeks.append(Counter())
        week = weeks[index]
        week["total", "stories"] += 1
        week["source", item["source"]] += 1
        for tag in set(item["tags"]):
            week["topic", tag] += 1
    return weeks


def trends(root: Path, history: list[dict], today: date) -> dict[Path, str]:
    weeks = cohorts(history, today)
    bounds = [(today - timedelta(days=i * 7 + 6), today - timedelta(days=i * 7))
              for i in range(len(weeks))]
    total = ("total", "stories")
    keys = sorted(set().union(*weeks) | {total} | {("topic", k) for k in TOPICS})
    output = StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["start_utc", "end_utc", "kind", "label", "count", "stories", "share_pct"])
    for week, (start, end) in reversed(list(zip(weeks, bounds))):
        n = week[total]
        for key in keys:
            writer.writerow([start, end, *key, week[key], n,
                             round(100 * week[key] / n, 2) if n else ""])

    recent = weeks[:4][::-1]
    sources = sorted((k for k in keys if k[0] == "source" and any(w[k] for w in recent)),
                     key=lambda k: (-sum(w[k] for w in recent), k[1]))
    rows = sorted((("topic", tag) for tag in TOPICS),
                  key=lambda k: (-sum(w[k] for w in recent), k[1])) + sources[:6]
    height = 166 + len(rows) * 32
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="780" height="{height}" '
           f'viewBox="0 0 780 {height}" role="img" aria-label="Veille hebdomadaire par thème et par source">',
           f'<rect width="780" height="{height}" rx="14" fill="#101820"/>']

    def label(x: int, y: int, text: str, size: int = 15, color: str = "#e7eff6",
              align: str = "start") -> None:
        svg.append(f'<text x="{x}" y="{y}" text-anchor="{align}" fill="{color}" '
                   f'font-size="{size}" font-family="sans-serif">{escape(text)}</text>')

    label(24, 34, "Veille hebdomadaire", 21)
    label(756, 33, "Articles · Plus la case est foncée, plus la part est faible", 14,
          "#acc1cf", "end")
    label(24, 70, "Fin de semaine · UTC")
    label(24, 94, "Articles retenus", 15, "#acc1cf")
    for j, (_, end) in enumerate(bounds[:4][::-1]):
        x = 299 + 130 * j
        label(x, 70, end.isoformat(), 15, "#e7eff6", "middle")
        label(x, 94, str(recent[j][total]), 15, "#acc1cf", "middle")

    doc = ["# Weekly coverage", "", f"Through {today} UTC · [All periods and counts](../data/trends.csv)",
           "", "Each column covers seven publication dates. The latest day can still change. "
           "The archive includes retrospective selections. Search gaps and editorial choices affect every column.",
           "", "Each cell shows the story count and its share of that column. A dash means no sample. "
           "Zero means no matching story in the sample. Stories can have multiple topics. "
           "Source names identify publishers, including research archives and regulators.",
           "", "The chart shows nine focus topics and the six most frequent source labels over 28 days. "
           "Color steps start at 0%, above 0%, 10%, 20%, 30% and 40%. "
           "The tables include all observed labels in this window. "
           "AGI counts describe coverage of generality and autonomy, never distance to AGI.",
           "", "The CSV uses rolling seven-day periods anchored to the report date. "
           "Compare periods within one export. Late additions can revise historical counts."]
    for kind, title in [("topic", "Topics"), ("source", "Sources")]:
        headers = [f"{a} – {b} ({w[total]})" for (a, b), w in zip(bounds[:4][::-1], recent)]
        doc.extend(["", f"## {title}", "", "| Label | " + " | ".join(headers) + " |",
                    "|---|---:|---:|---:|---:|"])
        for key in keys:
            if key[0] != kind or (key not in rows and not any(w[key] for w in recent)):
                continue
            values = [f"{w[key]} ({w[key] / w[total]:.0%})" if w[total] else "—" for w in recent]
            doc.append("| " + key[1].replace("|", "&#124;") + " | " + " | ".join(values) + " |")

    for i, key in enumerate(rows):
        topic = key[0] == "topic"
        y = 132 + i * 32 + (0 if topic else 24)
        if i == len(TOPICS):
            label(24, y - 28, "PRINCIPALES SOURCES", 12, "#91baff")
        name = TOPICS[key[1]] if topic else key[1]
        start = 0 if topic else len(TOPICS)
        if i == start or sum(w[key] for w in recent) != sum(w[rows[i-1]] for w in recent):
            rank = i - start + 1
        label(10, y, f"{rank}.", 12)
        label(34, y, name if len(name) <= 22 else name[:21] + "…")
        palette = (["#1b2935", "#184342", "#216560", "#277e75", "#62cdb9", "#a0efdb"]
                   if topic else ["#1b2935", "#203854", "#2c5279", "#366798", "#86bafa", "#b8d9ff"])
        for j, week in enumerate(recent):
            count, n = week[key], week[total]
            level = min(5, 1 + 10 * count // n) if count else 0
            x = 299 + j * 130
            svg.append(f'<rect x="{x-62}" y="{y-20}" width="124" height="27" rx="5" '
                       f'fill="{palette[level]}"/>')
            label(x, y, str(count) if n else "—", 15,
                  "#101820" if level >= 4 else "#f2f7fc", "middle")
    return {root / "assets/trends.svg": "\n".join(svg + ["</svg>", ""]),
            root / "docs/trends.md": "\n".join(doc) + "\n",
            root / "data/trends.csv": output.getvalue()}
