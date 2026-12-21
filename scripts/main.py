import argparse
import json
from dataclasses import asdict
from datetime import UTC, datetime, timedelta
from pathlib import Path

from scripts.feeds import fetch_all, parse_entries
from scripts.rank import rank_articles
from scripts.render import dashboard, digest
from scripts.summarize import fallback, review

ROOT = Path(__file__).resolve().parents[1]


def load(path: Path) -> dict:
    text = path.read_text()
    try:
        return json.loads(text)
    except ValueError:
        import yaml
        return yaml.safe_load(text)


def write_changed(path: Path, content: str) -> bool:
    if path.exists() and path.read_text() == content:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(content)
    temp.replace(path)
    return True


def run(args: argparse.Namespace) -> int:
    config = load(ROOT / "config.yaml")
    state_path = ROOT / "data/seen.json"
    state = load(state_path)
    now = datetime.fromisoformat(args.now).astimezone(UTC) if args.now else datetime.now(UTC)
    day = now.date().isoformat()
    date_path = ROOT / f"digests/{day[:4]}/{day[5:7]}/{day}.md"
    if args.index_only:
        for path, content in dashboard(ROOT, state["history"], now).items():
            if not args.dry_run:
                write_changed(path, content)
        return 0
    sources = load(ROOT / "sources.yaml")["sources"]
    if args.fixture:
        articles = parse_entries(Path(args.fixture).read_bytes(),
                                 {"name": "Fixture", "type": "synthetic", "weight": 4})
        status = {"Fixture": f"ok ({len(articles)} entries)"}
    else:
        articles, status = fetch_all(sources, config["max_feed_bytes"])
    for name, result in status.items():
        print(f"{name}: {result}")
    if not any(x.startswith("ok") for x in status.values()):
        print("No feeds available; no files or state modified.")
        return 1
    start = now - timedelta(hours=config["lookback_hours"])
    if state.get("last_success"):
        previous = datetime.fromisoformat(state["last_success"])
        start = min(start, max(now - timedelta(hours=config["max_catchup_hours"]), previous))
    candidates = rank_articles(articles, config, set(state["urls"]), start, now)
    candidates = candidates[:config["max_candidates"]]
    if date_path.exists() and not args.dry_run:
        print("Today's digest exists. No duplicate publication.")
        return 0
    if not candidates:
        print("No relevant new stories.")
        return 0
    if args.export:
        print(json.dumps([asdict(a) for a in candidates], default=str, ensure_ascii=False))
        return 0
    lang = args.lang
    if lang not in {"fr", "en"}:
        raise ValueError("DIGEST_LANG must be fr or en")
    if args.review:
        stories = review(Path(args.review), candidates, config["max_topics"])
        mode = "Codex — automated, not manually reviewed"
    elif args.dry_run:
        stories, mode = fallback(candidates, config["max_topics"]), "DRY RUN — links only"
    else:
        stories, mode = fallback(candidates, config["max_topics"]), "links only"
    if not stories:
        print("No stories met editorial threshold.")
        return 0
    content = digest(day, stories, candidates, mode, lang, status)
    if args.dry_run:
        print(content)
        return 0
    if args.fixture:
        raise ValueError("Synthetic fixtures may only be used with --dry-run")
    lookup = {item.id: item for item in candidates}
    for story in stories:
        for item_id in story.article_ids:
            a = lookup[item_id]
            state["urls"].append(a.url)
        a = lookup[story.article_ids[0]]
        state["history"].append({"date": day, "title": a.title, "url": a.url,
                                 "source": a.source, "score": story.impact, "tags": list(a.tags)})
    state["urls"] = sorted(set(state["urls"]))
    state["last_success"] = now.isoformat()
    write_changed(date_path, content)
    write_changed(state_path, json.dumps(state, ensure_ascii=False, indent=2) + "\n")
    for path, value in dashboard(ROOT, state["history"], now).items():
        write_changed(path, value)
    print(f"Published {len(stories)} stories locally.")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate an AI engineering digest")
    parser.add_argument("--dry-run", action="store_true", help="No API calls or file writes")
    parser.add_argument("--fixture", help="Synthetic RSS fixture (dry-run only)")
    parser.add_argument("--now", help="Fixed ISO timestamp for reproducible local testing")
    parser.add_argument("--index-only", action="store_true", help="Refresh README and charts")
    parser.add_argument("--export", action="store_true")
    parser.add_argument("--review")
    parser.add_argument("--lang", choices=["fr", "en"], default="fr")
    args = parser.parse_args()
    if args.fixture and not args.dry_run:
        parser.error("--fixture requires --dry-run")
    raise SystemExit(run(args))


if __name__ == "__main__":
    main()
