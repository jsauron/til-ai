"""Merge only the bot PR that reproduces the tested Drive edition."""
import json
import os
import subprocess
import time
from datetime import date
from urllib.parse import urlencode

from scripts.pr import REPO
from scripts.publish import BOT, CREDIT, ORIGIN, git, require, ROOT


def api(method, path, **fields):
    args = ["gh", "api", "--method", method, f"repos/{REPO}/{path}"]
    for key, value in fields.items():
        args.extend(["-f", f"{key}={value}"])
    return json.loads(subprocess.check_output(args, cwd=ROOT, text=True))


def check_pr(pr, branch, head):
    require(pr["state"] == "open" and not pr["draft"] and pr["user"]["login"] == BOT,
            "PR non autorisée pour la fusion automatique")
    for side, ref in (("base", "main"), ("head", branch)):
        target = pr[side]
        require(target["repo"]["full_name"] == REPO and target["ref"] == ref,
                f"La référence {side} a changé")
    require(pr["head"]["sha"] == head, "Le commit de la PR a changé")
    require(pr["commits"] == 1, "La PR doit contenir uniquement le commit du jour")


def check_main(base):
    # A PR opened before a change to main can still report the old base SHA.
    # Only the live ref tells us if the tested checkout is still current.
    require(git("ls-remote", "--exit-code", "origin", "refs/heads/main").split()[0] == base,
            "main a changé depuis la validation")


def publish(day, base):
    branch = f"veille/{day}"
    for opts in ((), ("--push",)):
        require(git("remote", "get-url", *opts, "--all", "origin") == ORIGIN, "Dépôt inattendu")
    require(git("branch", "--show-current") == branch and git("rev-parse", "HEAD^") == base,
            "Branche ou base différente de celle de l’import")
    require(not git("status", "--porcelain"), "Copie modifiée après les contrôles")
    tree = git("rev-parse", "HEAD^{tree}")
    query = urlencode(dict(state="all", head=f"jsauron:{branch}", base="main"))
    matches = api("GET", "pulls?" + query)
    require(len(matches) <= 1, "Plusieurs PR pour cette édition")
    if matches and matches[0]["state"] == "closed":
        require(matches[0]["merged_at"], "PR fermée sans fusion. Revue manuelle requise.")
        print("Édition déjà fusionnée", matches[0]["html_url"])
        return

    ref = "refs/heads/" + branch
    check_main(base)
    if git("ls-remote", "origin", ref):
        # A retry can produce a different commit timestamp. Compare the entire
        # resulting tree, without checking out or running the remote branch.
        git("fetch", "--no-tags", "origin", ref)
        head = git("rev-parse", "FETCH_HEAD")
        require(git("rev-list", "--parents", "-1", head).count(" ") == 1,
                "Historique de branche inattendu")
        git("merge-base", "--is-ancestor", head + "^", base)
        require(git("merge-tree", "--write-tree", base, head) == tree,
                "Le contenu distant diffère de l’édition testée")
    else:
        require(not matches, "La branche de la PR a disparu")
        head = git("rev-parse", "HEAD")
        git("push", "origin", f"{head}:{ref}")

    item = matches[0] if matches else api(
        "POST", "pulls", head=branch, base="main", title=f"Veille IA du {day}",
        body="Édition préparée avec Codex. Tests et graphiques contrôlés avant fusion.\n\n" + CREDIT)
    print(item["html_url"], flush=True)
    path = f"pulls/{item['number']}"
    # GitHub computes mergeability asynchronously just after opening a PR.
    for _ in range(10):
        pr = api("GET", path)
        check_pr(pr, branch, head)
        if pr["mergeable"] is not None:
            break
        time.sleep(2)
    require(pr["mergeable"] is True, "Fusion impossible ou encore en cours de calcul")
    check_main(base)
    result = api("PUT", path + "/merge", sha=head, merge_method="merge")
    require(result.get("merged") is True and result.get("sha"), "Fusion non confirmée")
    merged = result["sha"]
    git("fetch", "--no-tags", "origin", "refs/heads/main")
    git("merge-base", "--is-ancestor", head, merged)
    git("merge-base", "--is-ancestor", merged, "FETCH_HEAD")
    require(git("rev-parse", merged + "^{tree}") == tree, "Contenu fusionné à vérifier")
    print("Édition confirmée sur main", day, merged)


if __name__ == "__main__":
    require(os.environ["GITHUB_REPOSITORY"] == REPO and os.environ["GITHUB_REF"] == "refs/heads/main",
            "Import réservé à la branche main de " + REPO)
    publish(date.fromisoformat(os.environ["DAY"]), os.environ["GITHUB_SHA"])
