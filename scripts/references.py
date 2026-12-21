"""Record web reviews and validate immutable daily comparison snapshots."""
import argparse
import json
from datetime import UTC, date, datetime
from math import isfinite
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CURRENT = "data/comparisons.json"
PANELS = {"agi", "adaptation", "rag", "llm"}


def archive(day: date) -> str:
    return f"data/releves/{day.isoformat()}.json"


def check(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def groups(data: dict) -> dict:
    result = dict(data["panels"])
    check(set(result) == PANELS, "Rubriques incomplètes")
    seen = set()
    for provider, model, incoming, outgoing in data["prices"]:
        check(provider in data["links"] and bool(model) and (provider, model) not in seen,
              "Tarif inconnu ou en double")
        seen.add((provider, model))
        for price in (incoming, outgoing):
            check(type(price) in (float, int) and isfinite(price) and price >= 0, "Tarif invalide")
    for name, url in data["links"].items():
        rows = [r for r in data["prices"] if r[0] == name]
        check(bool(rows) and name not in result, "Fournisseur sans modèle")
        result[name] = {"source": url, "rows": rows}
    for key, group in result.items():
        url = urlsplit(group["source"])
        check(url.scheme == "https" and bool(url.hostname) and not url.username, "Source invalide")
        if key in PANELS:
            rows = group["rows"]
            check(bool(rows) and len({r[0] for r in rows}) == len(rows), "Série vide ou doublon")
            for name, value, extra in rows:
                gain = extra if key == "rag" else 0
                check(bool(name) and 0 <= value <= value + gain <= 100, "Score invalide")
    return result


def reviewed(old: dict, candidate: dict, day: date, checked: set[str]) -> dict:
    before, after = groups(old), groups(candidate)
    check(date.fromisoformat(old["checked"]) < day <= datetime.now(UTC).date(), "Date incohérente")
    check(before.keys() <= after.keys() and checked <= after.keys(), "Périmètre invalide")
    dates = dict(old["verified"])
    for key, group in after.items():
        if key in checked:
            dates[key] = day.isoformat()
        else:
            check(before.get(key) == group, f"Changement sans vérification : {key}")
    return {k: candidate[k] for k in ("links", "prices", "panels")} | {
        "checked": day.isoformat(), "verified": dates}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("day", type=date.fromisoformat)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--verified", nargs="*", required=True)
    args = parser.parse_args()
    current = ROOT / CURRENT
    old = json.loads(current.read_text())
    check(json.loads((ROOT / archive(date.fromisoformat(old["checked"]))).read_text()) == old,
          "Le dernier relevé ne correspond pas au fichier courant")
    data = reviewed(old, json.loads(args.candidate.read_text()), args.day, set(args.verified))
    text = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    target = ROOT / archive(args.day)
    with target.open("x") as handle:
        handle.write(text)
    current.write_text(text)


if __name__ == "__main__":
    main()
