import csv
import unittest
from datetime import date, timedelta
from io import StringIO
from pathlib import Path
from xml.etree import ElementTree

from scripts.trends import cohorts, trends

DAY = date(2026, 1, 2)


def article(age: int) -> dict:
    return {"date": (DAY - timedelta(days=age)).isoformat(),
            "tags": ["agi", "agi", "evals"], "source": "A & B"}


class TrendTests(unittest.TestCase):
    def test_week_boundaries(self) -> None:
        weeks = cohorts([article(n) for n in [-1, 0, 6, 7, 27, 28]], DAY)
        self.assertEqual([w["total", "stories"] for w in weeks], [2, 1, 0, 1, 1])
        self.assertEqual(weeks[0]["topic", "agi"], 2)
        self.assertEqual(weeks[0]["topic", "evals"], 2)

    def test_empty_archive(self) -> None:
        files = trends(Path("."), [], DAY)
        ElementTree.fromstring(files[Path("assets/trends.svg")])
        self.assertIn("—", files[Path("docs/trends.md")])

    def test_export_and_missing_sample(self) -> None:
        history = [article(0), dict(article(1), tags=["rag"])]
        files = trends(Path("."), history, DAY)
        self.assertEqual(files, trends(Path("."), history[::-1], DAY))
        ElementTree.fromstring(files[Path("assets/trends.svg")])
        rows = csv.DictReader(StringIO(files[Path("data/trends.csv")]))
        agi = [r for r in rows if r["label"] == "agi"]
        self.assertEqual(agi[-1]["share_pct"], "50.0")
        self.assertEqual(agi[-2]["share_pct"], "")
        self.assertEqual(agi[-1]["start_utc"], "2025-12-27")
