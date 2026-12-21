"""Build the public evidence index and directed publication graph offline."""
import json
from pathlib import Path

TYPES = {
    "Official": "Provider or institutional announcement",
    "Reported": "Journalistic reporting",
    "Research note": "Research summary without verified peer review",
    "Case study": "Customer example",
    "Regulator": "Authority statement or guidance",
    "Preprint": "Manuscript with unconfirmed peer review",
    "Peer reviewed": "Verified proceedings or journal publication",
    "Replicated": "Independent replication linked in related evidence",
    "Opinion": "Forecast or interpretation",
}


def audit_state(checked: bool, selected: int) -> str:
    if not checked:
        return "No search log"
    return "Selected" if selected else "Checked, none retained"


def build(root: Path, history: list[dict]) -> dict[Path, str]:
    def load(name: str) -> dict:
        return json.loads((root / "data" / name).read_text())

    registry = load("sources.json")
    checks = load("checks.json")
    topics = load("../config.yaml")["topics"]
    if len({x["url"] for x in history}) != len(history):
        raise ValueError("Repeated publication")
    sources = ["# Web research directory", "", f"Last probe · {registry['checked']}", "",
               "Page returned means a web search reader returned content. It does not certify every article or future access. Recheck before citing.", "",
               "| Area | Entry point | Probe |", "|---|---|---|"]
    for row in registry["entries"]:
        url = row["url"]
        sources.append(f"| {row['area']} | [{url[8:-1]}]({url}) | {row['status']} |")
    audit = ["# Coverage log", "", "Search counts cover logged domain targets only. Archive counts include all editions. Missing logs remain unknown.", ""]
    for date, run in sorted(checks.items(), reverse=True):
        audit.extend([f"## {date} · {run['scope']}", "",
                      "| Topic | Domains searched | Selected in search | Archived | Status |",
                      "|---|---|---:|---:|---|"])
        for topic in sorted(set(topics) | set(run["queries"])):
            subset = [x for x in history if topic in x["tags"]]
            count = sum(x["url"] in run["candidates"] for x in subset)
            hosts = run["queries"].get(topic, [])
            audit.append(f"| {topic} | {', '.join(hosts) or '—'} | {count} | {len(subset)} | {audit_state(bool(hosts), count)} |")
        audit.extend(["", "### Reviewed links", ""])
        for url in run["candidates"]:
            role = next(("Selected" if url == x["url"] else "Related" for x in history
                         if url in [x["url"], *x.get("related", [])]), "Excluded")
            audit.append(f"- {role} · <{url}>")
    nodes = {}
    edges = []
    index = ["# Evidence ledger", "", *[f"- **{k}** · {v}" for k, v in TYPES.items()],
             "", "| Date | Publication | Evidence | Topics |", "|---|---|---|"]
    for row in sorted(history, key=lambda x: x["date"], reverse=True):
        url = row["url"]
        if row["evidence"] not in TYPES or (row["evidence"] == "Replicated" and not row.get("related")):
            raise ValueError(f"Check evidence for {url}")
        title = row["title"].replace("|", "&#124;")
        index.append(f"| {row['date']} | [{title}]({url}) | {row['evidence']} | {', '.join(row['tags'])} |")
        nodes[url] = {"kind": "publication", "label": title}
        for kind, field in [("source", "source"), ("topic", "tags"), ("entity", "entities"),
                            ("author", "authors"), ("benchmark", "benchmarks"), ("related", "related")]:
            labels = [row[field]] if field == "source" else row.get(field, [])
            for label in labels:
                key = f"{kind}:{label}"
                nodes[key] = {"kind": kind, "label": label}
                edges.append([url, kind, key])
    return {root / "docs/sources.md": "\n".join(sources) + "\n",
            root / "docs/coverage.md": "\n".join(audit) + "\n",
            root / "docs/evidence.md": "\n".join(index) + "\n",
            root / "data/graph.json": json.dumps({"nodes": nodes, "edges": edges}, ensure_ascii=False, indent=2) + "\n"}
