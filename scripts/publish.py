"""Validate one daily edition and publish only explicitly selected paths."""
import argparse
import json
import subprocess
from datetime import UTC, date, datetime, time, timedelta
from pathlib import Path

from scripts.references import CURRENT, archive, reviewed
from scripts.render import dashboard
from scripts.story_sources import valid_source, validate_sources

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://github.com/jsauron/til-ai.git"
AUTHOR = "jsauron <36155932+jsauron@users.noreply.github.com>"
BOT = "github-actions[bot]"
MAIL = "41898283+github-actions[bot]@users.noreply.github.com"


CREDIT = "Co-authored-by: Codex <codex@openai.com>"


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def validate(old: dict, new: dict, log: dict, day: date, digest: str, brief: str) -> None:
    cutoff = datetime.combine(day, time(6), UTC)
    require(datetime.fromisoformat(log["cutoff"]) == cutoff, "Wrong UTC cutoff")
    require(bool(log["queries"]) and bool(log["candidates"]), "Missing search log")
    n = len(old["history"])
    require(new["history"][:n] == old["history"], "Archive changed")
    added = new["history"][n:]
    urls = {row["url"] for row in added}
    seen = set(old["urls"])
    require(bool(added) and len(urls) == len(added) and not seen & urls, "No unique news")
    require(len(new["urls"]) == len(set(new["urls"])), "Duplicate URL index")
    require(set(new["urls"]) == seen | urls, "URL index mismatch")
    require(day.isoformat() in digest and day.isoformat() in brief, "Missing edition date")
    validate_sources(digest)
    validate_sources(brief)
    require(any(url in brief for url in urls), "Missing brief source")
    for row in added:
        url = row["url"]
        require(valid_source(url), "Invalid source URL")
        require(url in log["candidates"] and url in digest, "Missing source")
        stamp = datetime.fromisoformat(row["published_at"])
        require(stamp.tzinfo is not None and cutoff - timedelta(days=1) <= stamp < cutoff,
                "Outside publication window")
        require(stamp.astimezone(UTC).date().isoformat() == row["date"], "Wrong source date")


def commit_daily(key: str, *, drive: bool = False) -> None:
    # Drive already runs the suite and the hook before pushing. Only its bot
    # commits skip the duplicate pull_request run that would need approval.
    extra = ["-m", "[skip ci]"] if drive else []
    git("-c", "user.name=" + BOT, "-c", "user.email=" + MAIL, "commit",
        "--author", AUTHOR, "-m", f"Daily AI briefing {key} (Codex)", *extra, "-m", CREDIT)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("day", type=date.fromisoformat)
    parser.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    day = args.day
    key = day.isoformat()
    issue = f"digests/{day:%Y/%m}/{key}.md"
    brief = f"docs/brief-{key}.md"
    require(git("branch", "--show-current") == "main", "Wrong branch")
    require(git("remote", "get-url", "--push", "--all", "origin") == ORIGIN, "Wrong target")
    require(not git("diff", "--cached", "--name-only"), "Existing staged changes")
    require(not git("ls-tree", "--name-only", "HEAD", "--", issue, brief), "Already issued")
    state, checks = "data/seen.json", "data/checks.json"
    old = json.loads(git("show", "HEAD:" + state))
    new = json.loads((ROOT / state).read_text())
    logs = json.loads((ROOT / checks).read_text())
    log = logs.pop(key)
    require(logs == json.loads(git("show", "HEAD:" + checks)), "Search archive changed")
    validate(old, new, log, day, (ROOT / issue).read_text(), (ROOT / brief).read_text())
    previous = json.loads(git("show", "HEAD:" + CURRENT))
    prior_path = archive(date.fromisoformat(previous["checked"]))
    require(json.loads(git("show", "HEAD:" + prior_path)) == previous,
            "Previous snapshot mismatch")
    current = json.loads((ROOT / CURRENT).read_text())
    verified = {k for k, v in current["verified"].items() if v == key}
    require(reviewed(previous, current, day, verified) == current, "Invalid daily review")
    snapshot = archive(day)
    require(not git("ls-tree", "--name-only", "HEAD", "--", snapshot), "Existing snapshot")
    require(json.loads((ROOT / snapshot).read_text()) == current, "Mismatched snapshot")
    if args.publish:
        subprocess.run(["python3.12", "-m", "scripts.main", "--index-only",
                        "--now", key + "T06:00:00Z"], cwd=ROOT, check=True)
    outputs = dashboard(ROOT, new["history"], datetime.combine(day, time(6), UTC))
    paths = [issue, brief, state, checks, CURRENT, snapshot, "data/benchmarks.json"]
    for key_name in current["panels"]:
        svg = f"assets/comparaison-{key_name}.svg"
        if ROOT / svg not in outputs and git("ls-tree", "--name-only", "HEAD", "--", svg):
            require(not (ROOT / svg).exists(), "Retirer le graphique périmé " + svg)
            paths.append(svg)
    for path, content in outputs.items():
        require(path.read_text() == content, f"Stale output {path.name}")
        paths.append(str(path.relative_to(ROOT)))
    changes = set(git("diff", "--name-only").splitlines())
    changes.update(git("ls-files", "--others", "--exclude-standard").splitlines())
    require(changes <= set(paths), "Unrelated changes")
    subprocess.run(["python3.12", "-m", "unittest", "discover", "-s", "tests"],
                   cwd=ROOT, check=True)
    if not args.publish:
        print("Validated locally. No commit or push.")
        return
    require(git("ls-remote", "origin", "refs/heads/main").split()[0] == git("rev-parse", "HEAD"),
            "Local and remote main differ")
    from scripts.pr import start, submit
    start("veille/" + key)
    git("add", "--", *paths)
    git("diff", "--cached", "--check")
    commit_daily(key)
    submit()


if __name__ == "__main__":
    main()
