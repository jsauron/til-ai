"""Import one approved daily Drive edition. Never commit the raw envelope."""
import json
import os
import re
import subprocess
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from scripts.evidence import TYPES
from scripts.publish import CURRENT, ROOT, archive, commit_daily, git, require, reviewed, validate


def read_drive(path="", **params):
    url = "https://www.googleapis.com/drive/v3/files" + path + "?" + urlencode(params)
    req = Request(url, headers={"Authorization": "Bearer " + os.environ["DRIVE_TOKEN"]})
    with urlopen(req, timeout=25) as response:
        body = response.read(1000001)
    require(len(body) <= 1000000, "Oversized response")
    return json.loads(body)


def fetch(key, read=read_drive):
    folder = os.environ["DRIVE_FOLDER"]
    require(re.fullmatch(r"[\w-]+", folder), "Invalid folder")
    result = read(q=f"'{folder}' in parents and trashed=false and name='{key}.json'",
                  fields="nextPageToken,files(id,mimeType)")
    files = result["files"]
    require(not result.get("nextPageToken") and len(files) <= 1, "Duplicate daily file")
    if not files:
        return None
    item = files[0]
    require(item["mimeType"] == "application/json" and re.fullmatch(r"[\w-]+", item["id"]),
            "Invalid daily file")
    return read("/" + item["id"], alt="media")


def load(path):
    return json.loads(Path(path).read_text())


def save(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def prepare(day, obj):
    key = day.isoformat()
    require(obj.get("schema") == "til-ai.daily.v1" and obj.get("day") == key
            and obj.get("publish") is True, "Unapproved edition")
    old = load("data/seen.json")
    checks = load("data/checks.json")
    require(key not in checks, "Duplicate edition")
    rows = obj["stories"]
    require(isinstance(rows, list) and 1 <= len(rows) <= 8, "Invalid story count")
    fields = set("title url published_at date tags score source evidence entities".split())
    for row in rows:
        require(set(row) == fields and row["evidence"] in TYPES
                and type(row["score"]) in (int, float) and 0 <= row["score"] <= 100
                and all(isinstance(row[k], str) and row[k].strip()
                        for k in fields - {"tags", "score", "entities"})
                and all(isinstance(row[k], list) and all(isinstance(x, str) for x in row[k])
                        for k in ("tags", "entities")), "Invalid story")
    state = old | {"history": old["history"] + rows, "urls": old["urls"] + [r["url"] for r in rows]}
    log = {k: obj["checks"][k] for k in ("scope", "queries", "candidates")}
    log["cutoff"] = obj["cutoff"]
    require(isinstance(log["queries"], dict) and isinstance(log["candidates"], list), "Invalid log")
    digest, brief = obj["digest_md"], obj["brief_md"]
    validate(old, state, log, day, digest, brief)
    previous = load(CURRENT)
    # No new verification date unless the exact price row and source match.
    verified = set()
    for provider, url in previous["links"].items():
        prices = [r for r in previous["prices"] if r[0] == provider]
        if {"source": url, "rows": prices, "verified": key} in obj.get("prices", []):
            verified.add(provider)
    for panel, group in previous["panels"].items():
        if (group | {"verified": key}) in obj.get("benchmarks", []):
            verified.add(panel)
    current = reviewed(previous, previous, day, verified)
    issue = Path(f"digests/{day:%Y/%m}/{key}.md")
    issue.parent.mkdir(parents=True, exist_ok=True)
    for path, content in [(issue, digest), (Path(f"docs/brief-{key}.md"), brief)]:
        with path.open("x") as out:
            out.write(content.rstrip() + "\n")
    save("data/seen.json", state)
    save("data/checks.json", checks | {key: log})
    save(CURRENT, current)
    save(archive(day), current)
    subprocess.run([sys.executable, "-m", "scripts.main", "--index-only", "--now",
                    key + "T06:00:00Z"], check=True)
    subprocess.run([sys.executable, "-m", "scripts.publish", key], check=True)


def main():
    os.chdir(ROOT)
    today = datetime.now(UTC).date()
    last = load(CURRENT)["checked"]
    for day in (today - timedelta(days=1), today):
        key = day.isoformat()
        if key <= last or Path(f"docs/brief-{key}.md").exists():
            continue
        obj = fetch(key)
        if obj is None or obj.get("publish") is False:
            continue
        os.environ.pop("DRIVE_TOKEN")
        prepare(day, obj)
        if os.environ.get("PUBLISH") == "yes":
            git("switch", "-c", "veille/" + key)
            # scripts.publish rejects any unrelated change in this clean checkout.
            git("add", "-A", "--", "README.md", "data", "docs", "assets", "digests")
            commit_daily(key)
            with open(os.environ["GITHUB_OUTPUT"], "a") as output:
                print("day=" + key, file=output)
        print("Validated", key)
        return
    print("No new approved edition.")


if __name__ == "__main__":
    main()
