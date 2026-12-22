"""Publish the current feature branch through a tested GitHub pull request."""
import os
import subprocess
import sys
import time
from scripts.publish import git, require, ROOT, ORIGIN, CREDIT

REPO = "jsauron/til-ai"


def start(name):
    require(git("branch", "--show-current") == "main", "Partir de main")
    require(git("rev-parse", "HEAD") == git("ls-remote", "origin", "refs/heads/main").split()[0],
            "Synchroniser main")
    git("switch", "-c", name)


def submit():
    branch = git("branch", "--show-current")
    require(branch.startswith(("evolution/", "veille/")), "Branche dédiée requise")
    require(not git("status", "--porcelain"), "Modifications locales à examiner")
    for option in [[], ["--push"]]:
        require(git("remote", "get-url", *option, "--all", "origin") == ORIGIN, "Dépôt inattendu")
    sha = git("rev-parse", "HEAD")
    subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], cwd=ROOT, check=True)
    env = dict(os.environ, GH_REPO=REPO, GH_PROMPT_DISABLED="1")
    if not env.get("GH_TOKEN"):
        env["GH_TOKEN"] = subprocess.check_output(
            ["gh", "auth", "token", "--hostname", "github.com", "--user", "jsauron"],
            text=True).strip()

    def gh(*args):
        return subprocess.check_output(["gh", *args], env=env, cwd=ROOT, text=True).strip()

    require(gh("api", "user", "--jq", ".login") == "jsauron", "Compte GitHub inattendu")
    git("push", "origin", f"{sha}:refs/heads/{branch}")
    url = gh("pr", "list", "--head", branch, "--base", "main", "--json", "url",
             "--jq", ".[0].url // empty")
    if not url:
        body = "Préparé avec Codex. Tests locaux réussis. Voir les commits pour les contributions."
        if CREDIT in git("log", "-1", "--format=%(trailers:key=Co-authored-by)").splitlines():
            body += "\n\n" + CREDIT
        url = gh("pr", "create", "--head", branch, "--base", "main",
                 "--title", git("log", "-1", "--format=%s"),
                 "--body", body)
    print(url, flush=True)
    for _ in range(90):
        run = gh("run", "list", "--event", "pull_request", "--commit", sha,
                 "--json", "workflowName,status,conclusion,headBranch",
                 "--jq", '[.[] | select(.workflowName=="TIL AI" and .headBranch=="'+branch+'")] | .[0] | .conclusion // empty')
        if run:
            require(run == "success", "Tests GitHub en échec. PR conservée.")
            break
        time.sleep(10)
    else:
        raise SystemExit("Tests non confirmés. PR conservée.")
    gh("pr", "merge", url, "--merge", "--match-head-commit", sha)
    require(gh("pr", "view", url, "--json", "state", "--jq", ".state") == "MERGED", "Fusion en attente")
    git("fetch", "origin", "main")
    git("merge-base", "--is-ancestor", sha, "FETCH_HEAD")
    git("switch", "main")
    git("merge", "--ff-only", "FETCH_HEAD")
    print("Fusion vérifiée", git("rev-parse", "HEAD"))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        require(not git("status", "--porcelain"), "Copie non propre")
        start("evolution/" + sys.argv[1])
    else:
        submit()
