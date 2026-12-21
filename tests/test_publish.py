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
