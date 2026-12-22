import os
import unittest
from datetime import date
from unittest.mock import patch
from scripts.comparisons import consensus
from scripts import pr


class PublicationFlow(unittest.TestCase):
    def test_comparable(self):
        day = date(2026, 12, 22)
        one = dict(lab="A", url="https://a.org", date="2026-12-01", checked=str(day),
                   protocol="same", rows=[["x", 80], ["y", 85]])
        two = dict(one, lab="B", url="https://b.org", rows=[["x", 82], ["y", 87]])
        for study in [one, dict(two, protocol="other"), dict(two, date="2025-01-01"),
                      dict(two, checked="2026-12-21"), dict(two, lab="A")]:
            self.assertFalse(consensus([one, study], day))
        self.assertEqual(consensus([one, two], day)[0][1], 81)

    @patch("builtins.print")
    def test_gate(self, output):
        for conclusion in ["failure", "success"]:
            def git(*args):
                return {"log":pr.CREDIT,"branch":"veille/test", "remote":pr.ORIGIN, "rev-parse":"abc"}.get(args[0], "")
            def cli(cmd, **kwargs):
                return {"api":"jsauron", "list":"", "create":"https://github.com/jsauron/til-ai/pull/1",
                        "merge":"", "view":"MERGED"}[cmd[2] if cmd[1]=="pr" else "api"] if cmd[1]!="run" else conclusion
            with patch.dict(os.environ, GH_TOKEN="mock"), patch.object(pr, "git", side_effect=git), \
                 patch.object(pr.subprocess, "run"), patch.object(pr.subprocess, "check_output", side_effect=cli) as calls:
                if conclusion=="failure":
                    with self.assertRaises(ValueError):
                        pr.submit()
                else:
                    pr.submit()
                create = next(c.args[0] for c in calls.call_args_list if c.args[0][1:3]==["pr","create"])
                self.assertIn(pr.CREDIT, create[-1].splitlines())
                merges = [c.args[0] for c in calls.call_args_list if c.args[0][1:3]==["pr","merge"]]
                self.assertEqual(len(merges), int(conclusion=="success"))
                if merges:
                    self.assertEqual(merges[0][-2:], ["--match-head-commit","abc"])
