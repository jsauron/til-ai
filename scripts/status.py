"""Check an edition against the live main branch without modifying the checkout."""
import argparse
import subprocess
from datetime import date
from scripts.publish import git, ORIGIN


def status(day):
    if any(git("remote", "get-url", *opts, "--all", "origin") != ORIGIN
           for opts in [(), ("--push",)]):
        return 2, "Dépôt inattendu. Vérification interrompue."
    remote = git("ls-remote", "--exit-code", "origin", "refs/heads/main").split()[0]
    if remote != git("rev-parse", "HEAD"):
        return 2, f"Version distante différente ({remote}). Vérifier les écarts avant publication."
    paths = [f"digests/{day:%Y/%m}/{day}.md", f"docs/brief-{day}.md",
             f"data/releves/{day}.json"]
    present = set(git("ls-tree", "-r", "--name-only", remote, "--", *paths).splitlines())
    missing = [p for p in paths if p not in present]
    if missing:
        return 1, f"Fichiers absents de main ({remote}) : " + ", ".join(missing)
    return 0, f"Édition du {day} confirmée sur main ({remote})."


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("day", type=date.fromisoformat)
    day = parser.parse_args().day
    try:
        code, message = status(day)
    except subprocess.CalledProcessError:
        code, message = 2, "Vérification impossible. Ne pas déduire que l’édition est absente."
    print(message)
    raise SystemExit(code)
