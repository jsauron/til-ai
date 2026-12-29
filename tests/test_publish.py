import unittest
from datetime import date

from scripts.publish import validate


class PublicationTests(unittest.TestCase):
    def check_row(self, stamp: str, seen: bool = False) -> None:
        url = "https://example.org/news"
        row = {"url": url, "published_at": stamp, "date": stamp[:10]}
        old = {"history": [], "urls": [url] if seen else []}
        new = {"history": [row], "urls": [url]}
        log = {"cutoff": "2026-12-22T06:00:00Z", "queries": {"agi": ["example.org"]},
               "candidates": [url]}
        doc = "2026-12-22 " + url
        validate(old, new, log, date(2026, 12, 22), doc, doc)

    def test_inclusive_start(self) -> None:
        self.check_row("2026-12-21T06:00:00Z")

    def test_invalid_times(self) -> None:
        for stamp in ("2026-12-22T06:00:00Z", "2026-12-21T05:59:59Z", "2026-12-22"):
            with self.assertRaises(ValueError):
                self.check_row(stamp)

    def test_seen(self) -> None:
        with self.assertRaises(ValueError):
            self.check_row("2026-12-22T04:00:00Z", True)

    def test_daily_credit(self):
        from unittest.mock import patch
        from scripts.publish import commit_daily
        with patch("scripts.publish.git") as git:
            commit_daily("2026-12-22")
            args = git.call_args.args
            self.assertEqual(args[args.index("--author") + 1],
                             "jsauron <36155932+jsauron@users.noreply.github.com>")
            self.assertEqual(args[-2:], ("-m", "Co-authored-by: Codex <codex@openai.com>"))
            self.assertEqual(args.count(args[-1]), 1)

    def test_graph_refresh(self):
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from unittest.mock import patch
        from types import SimpleNamespace
        from scripts import main
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "assets").mkdir()
            (root / "data").mkdir()
            (root / "config.yaml").write_text("{}")
            (root / "data/seen.json").write_text('{"history":[]}')
            stale = root / "assets/comparaison-llm.svg"
            stale.write_text("ancien")
            files = {root / ("assets/" + name + ".svg"): name for name in
                     ("comparaison-couts", "comparaison-rag", "trends", "providers", "topics")}
            with patch.object(main, "ROOT", root), patch.object(main, "dashboard", return_value=files):
                args = SimpleNamespace(now="2026-12-22T06:00:00Z", index_only=True, dry_run=True)
                main.run(args)
                self.assertTrue(stale.exists())
                args.dry_run = False
                main.run(args)
                self.assertFalse(stale.exists())
                for path, value in files.items():
                    self.assertEqual(path.read_text(), value)
