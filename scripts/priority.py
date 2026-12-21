"""Reproducible editorial selection for the rolling dashboard."""
from collections import Counter
from datetime import date
from math import isfinite

CORE = set("agi agents ai-coding evals fine-tuning inference llm-ops llms rag".split())
ADJACENT = set("governance infrastructure multimodal open-weights research security world-models".split())
EVIDENCE = {
    "Replicated": 10, "Peer reviewed": 9, "Regulator": 9, "Official": 8,
    "Preprint": 7, "Research note": 7, "Case study": 5, "Reported": 5, "Opinion": 1,
}


def points(item: dict, today: date) -> tuple[float, int, int, int]:
    age = (today - date.fromisoformat(item["date"])).days
    impact = item["score"]
    if type(impact) not in (int, float) or not isfinite(impact) or not 0 <= impact <= 100:
        raise ValueError("Editorial impact must be between 0 and 100")
    tags = set(item["tags"])
    fit = 20 if CORE & tags else 16 if ADJACENT & tags else 12
    return round(impact * 0.4, 1), 30 - age, fit, EVIDENCE.get(item.get("evidence"), 0)


def selection(history: list[dict], today: date) -> tuple[list[dict], str]:
    candidates = []
    for item in history:
        if 0 <= (today - date.fromisoformat(item["date"])).days < 30:
            parts = points(item, today)
            candidates.append((round(sum(parts), 1), parts, item))
    candidates.sort(key=lambda x: (-x[0], -x[1][1], -x[1][0], x[2]["url"]))
    chosen = []
    counts: Counter[str] = Counter()
    events = set()
    lines = [f"# Ranking audit · {today} UTC", "",
             "[How to read the scores](methodology.md) · Candidates in score order", "",
             "| Result | Article | Source group | Impact | Freshness | Fit | Evidence | Total |",
             "|---|---|---|---:|---:|---:|---:|---:|"]
    for total, parts, item in candidates:
        source = item["source"]
        group = "arXiv" if source.startswith("arXiv") else source.removesuffix(" DeepMind")
        event = item.get("event_id") or item["url"]
        if event in events:
            status = "Same event"
        elif counts[group] >= 2:
            status = "Source limit"
        elif len(chosen) >= 10:
            status = "Below cut"
        else:
            chosen.append(dict(item, priority=total))
            events.add(event)
            counts[group] += 1
            status = f"#{len(chosen)}"
        title = item["title"].replace("|", "&#124;").replace("\n", " ")
        breakdown = " | ".join(map(str, parts))
        lines.append(f"| {status} | [{title}](<{item['url']}>) | {group} | {breakdown} | {total} |")
    return chosen, "\n".join(lines) + "\n"
