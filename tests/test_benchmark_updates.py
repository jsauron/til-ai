from datetime import date
from unittest import TestCase

from scripts.benchmark_review import coverage
from scripts.comparisons import chart, status
from scripts.drive_sync import daily_review, load


class Updates(TestCase):
    def setUp(self):
        self.old = load("data/releves/2026-12-22.json")
        self.registry = load("data/benchmarks.json")
        self.day = date(2026, 12, 23)
        self.old["checked"] = "2026-12-22"
        self.old["verified"] = dict.fromkeys(self.old["verified"], "2026-12-22")
        for studies in self.registry.values():
            for study in studies:
                study["checked"] = "2026-12-22"
        panel = self.old["panels"]["agi"]
        self.item = dict(topic="agi", protocol=panel["subtitle"], source="https://arcprize.org/leaderboard",
                         verified=str(self.day), note="Test", rows=panel["rows"] + [["Test leader", 100, "10 $"]])

    def run_update(self, *items):
        return daily_review(self.old, self.registry, {"benchmark_updates": list(items)}, self.day)

    def test_leader(self):
        current, _ = self.run_update(self.item)
        self.assertNotEqual(self.old["panels"]["agi"], current["panels"]["agi"])
        self.assertEqual(current["verified"]["agi"], str(self.day))
        svg = chart("agi", current["panels"]["agi"])
        self.assertLess(svg.index("Test leader"), svg.index(self.old["panels"]["agi"]["rows"][0][0]))

    def test_invalid(self):
        for change in [dict(protocol="Autre"), dict(rows=[["A", 20, ""], ["B", 30, ""]]),
                       dict(verified="2026-12-22"), dict(source="https://example.org", date="2026-12-24")]:
            with self.assertRaises(ValueError):
                self.run_update(self.item | change)
        with self.assertRaises(ValueError):
            self.run_update(self.item, self.item)

    def test_study(self):
        study = self.registry["speed"][0]
        entry = dict(topic="speed", protocol=study["protocol"], lab="Test", date=str(self.day),
                     verified=str(self.day), source="https://example.org/test", rows=[["A", 2], ["B", 3]])
        _, result = self.run_update(entry)
        self.assertEqual(result["speed"][:-1], self.registry["speed"])
        new = result["speed"][-1]
        self.assertEqual(status(new["checked"], self.day, new["date"]), "Indicatif")

    def test_missing(self):
        current, reg = self.run_update()
        with self.assertRaises(ValueError):
            coverage(current, reg, {}, self.day)
        gaps = coverage(self.run_update(self.item)[0], reg, {}, self.day)
        self.assertEqual(len(gaps), 9)
        gaps["agi"] = "Indisponible"
        self.assertEqual(coverage(current, reg, {"benchmark_gaps": gaps}, self.day), gaps)
