import unittest
from datetime import date
from unittest.mock import patch

from scripts import drive_pr, publish


DAY = date(2026, 12, 25)
BRANCH = f"veille/{DAY}"


def ref(branch, sha):
    return {"ref": branch, "sha": sha, "repo": {"full_name": drive_pr.REPO}}


class DrivePublication(unittest.TestCase):
    def setUp(self):
        self.pr = dict(number=18, html_url="https://github.com/jsauron/til-ai/pull/18",
                       state="open", draft=False, mergeable=True, user={"login": publish.BOT}, commits=1,
                       head=ref(BRANCH, "local"), base=ref("main", "base"))
        self.existing = []
        self.remote = ""
        self.base = "base"
        self.result = {"merged": True, "sha": "merged"}
        self.tree = "tree"
        self.api = self.enterContext(patch.object(drive_pr, "api", side_effect=self.github))
        self.git = self.enterContext(patch.object(drive_pr, "git", side_effect=self.command))
        self.enterContext(patch("builtins.print"))

    def github(self, method, path, **args):
        if path.startswith("pulls?"):
            return self.existing
        if path == "pulls/18/merge":
            return self.result
        return self.pr

    def command(self, *args):
        if args[0] == "ls-remote":
            return self.base if args[-1] == "refs/heads/main" else self.remote
        if args[0] == "rev-parse":
            return {"HEAD^": "base", "HEAD": "local", "FETCH_HEAD": self.remote,
                    "HEAD^{tree}": "tree", "merged^{tree}": "tree"}[args[1]]
        return {"branch": BRANCH, "status": "", "remote": publish.ORIGIN,
                "merge-tree": self.tree, "rev-list": "remote oldbase",
                "push": "", "fetch": "", "merge-base": ""}[args[0]]

    def writes(self):
        return [c.args[0] for c in self.api.call_args_list if c.args[0] != "GET"]

    def test_publish_once_and_verify_merge(self):
        drive_pr.publish(DAY, "base")
        self.git.assert_any_call("push", "origin", f"local:refs/heads/{BRANCH}")
        self.assertEqual(self.writes(), ["POST", "PUT"])
        self.api.assert_any_call("PUT", "pulls/18/merge", sha="local", merge_method="merge")
        self.git.assert_any_call("merge-base", "--is-ancestor", "merged", "FETCH_HEAD")

    def test_resume_only_the_reproduced_bot_pr(self):
        self.remote = "remote"
        self.pr["head"]["sha"] = self.remote
        self.pr["base"]["sha"] = "oldbase"
        self.existing = [self.pr]
        drive_pr.publish(DAY, "base")
        self.assertNotIn("push", [c.args[0] for c in self.git.call_args_list])
        self.assertEqual(self.writes(), ["PUT"])
        self.api.assert_any_call("PUT", "pulls/18/merge", sha="remote", merge_method="merge")

    def test_changed_remote_content_stops_before_writing(self):
        self.remote, self.tree = "remote", "changed"
        with self.assertRaises(ValueError):
            drive_pr.publish(DAY, "base")
        self.assertEqual(self.writes(), [])

    def test_reject_manual_fork_changed_head_or_base(self):
        for change in (dict(state="closed"), dict(draft=True), dict(commits=2),
                       dict(user={"login": "someone"}), dict(head=ref(BRANCH, "other")),
                       dict(head=ref(BRANCH, "local") | {"repo": {"full_name": "other/fork"}}),
                       dict(base=ref("main", "base") | {"repo": {"full_name": "other/fork"}}),
                       dict(base=ref("dev", "base"))):
            with self.subTest(change=change), self.assertRaises(ValueError):
                drive_pr.check_pr(self.pr | change, BRANCH, "local")

    def test_live_main_changed_while_opening_pr(self):
        def move_main(method, path, **args):
            if method == "POST":
                self.base = "new"
            return self.github(method, path, **args)

        self.api.side_effect = move_main
        with self.assertRaisesRegex(ValueError, "main a changé"):
            drive_pr.publish(DAY, "base")
        self.assertEqual(self.writes(), ["POST"])

    def test_closed_pr_is_never_reopened(self):
        self.existing = [self.pr | dict(state="closed", merged_at=None)]
        with self.assertRaises(ValueError):
            drive_pr.publish(DAY, "base")
        self.existing[0]["merged_at"] = "2026-12-25T15:10:00Z"
        drive_pr.publish(DAY, "base")
        self.assertEqual(self.writes(), [])

    @patch("scripts.drive_pr.time.sleep")
    def test_wait_for_github_and_recheck_head(self, sleep):
        self.pr["mergeable"] = None
        sleep.side_effect = lambda _: self.pr.update(mergeable=True, head=ref(BRANCH, "changed"))
        with self.assertRaises(ValueError):
            drive_pr.publish(DAY, "base")
        self.assertEqual(self.writes(), ["POST"])

    def test_merge_refusal_fails_the_import(self):
        self.result = {"merged": False}
        with self.assertRaises(ValueError):
            drive_pr.publish(DAY, "base")

    def test_only_drive_skips_duplicate_ci(self):
        with patch.object(publish, "git") as git:
            for drive in (True, False):
                publish.commit_daily(str(DAY), drive=drive)
                self.assertEqual("[skip ci]" in git.call_args.args, drive)
                self.assertEqual(git.call_args.args[-1], publish.CREDIT)

    def test_recover_yesterday_before_advancing_snapshot(self):
        from scripts import drive_sync
        with patch.object(drive_sync, "datetime") as clock, \
             patch.object(drive_sync, "load", return_value={"checked": "2026-12-24"}), \
             patch.object(drive_sync.Path, "exists", return_value=False), \
             patch.object(drive_sync, "fetch", return_value={"publish": True}) as fetch, \
             patch.object(drive_sync, "prepare") as prepare, \
             patch.dict("os.environ", DRIVE_TOKEN="mock", PUBLISH="no"), \
             patch.object(drive_sync.os, "chdir"):
            clock.now.return_value.date.return_value = date(2026, 12, 26)
            drive_sync.main()
            fetch.assert_called_once_with("2026-12-25")
            prepare.assert_called_once_with(DAY, {"publish": True})
