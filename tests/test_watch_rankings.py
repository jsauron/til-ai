"""Regression checks for both the local dashboard and the Drive importer."""
from copy import deepcopy
from datetime import date
from unittest import TestCase

from scripts.benchmark_review import apply_updates, coverage, validate_pair
from scripts.comparisons import chart, consensus
from scripts.drive_sync import daily_review, load


class WatchRankings(TestCase):
    def setUp(self):
        self.day = date(2026, 12, 24)
        self.previous = load("data/releves/2026-12-23.json")
        self.registry = {}
        for topic, label in [("llm", "indice"), ("speed", "minutes")]:
            self.registry[topic] = [dict(
                title=topic, protocol=label, url="https://example.org/table",
                lab="Observer", live=True, date="2026-12-23", checked="2026-12-23",
                rows=[["A", 50], ["B", 40]])]
        self.registry["speed"][0].update(lower_is_better=True, unit=" min")

    def update(self, topic, rows):
        study = self.registry[topic][0]
        return dict(topic=topic, source=study["url"], protocol=study["protocol"], rows=rows,
                    date=str(self.day), verified=str(self.day), lab=study["lab"])

    def test_minutes_sort_up_and_scores_down(self):
        panel = dict(title="Test", subtitle="Test", rows=[["A", 30, "min"], ["B", 9, "min"]])
        self.assertLess(chart("", panel).index(">A<"), chart("", panel).index(">B<"))
        fast = chart("", panel | dict(lower_is_better=True))
        self.assertLess(fast.index(">B<"), fast.index(">A<"))

    def test_live_cohort_rotates_together_and_keeps_units(self):
        score = self.update("llm", [["B", 50], ["C", 40]])
        speed = self.update("speed", [["C", 10], ["B", 122]])
        with self.assertRaisesRegex(ValueError, "sélections"):
            daily_review(self.previous, self.registry, {"benchmark_updates": [score]}, self.day)
        current, reg = daily_review(self.previous, self.registry,
                                    {"benchmark_updates": [score, speed]}, self.day)
        self.assertEqual(current["panels"]["llm"], self.previous["panels"]["llm"])
        self.assertEqual(reg["speed"][0]["unit"], " min")
        self.assertEqual(reg["llm"][0]["date"], str(self.day))
        self.assertEqual(reg["speed"][0]["rows"], speed["rows"])
        for change in ({"date": "2026-12-23"}, {"rows": [["B", 0], ["C", 5]]}):
            with self.assertRaises(ValueError):
                apply_updates(current, deepcopy(self.registry), {"benchmark_updates": [speed | change]},
                              self.day, set())

    def test_reviewing_an_archive_does_not_refresh_active_leaders(self):
        current = deepcopy(self.previous)
        current["verified"].update(llm=str(self.day), agi=str(self.day))
        gaps = coverage(current, self.registry, {}, self.day)
        self.assertIn("llm", gaps)
        self.assertNotIn("agi", gaps)
        self.assertIn("speed", gaps)

    def test_live_observations_cannot_create_consensus(self):
        table = self.registry["llm"][0]
        other = table | dict(lab="Other", url="https://other.org/")
        self.assertEqual(consensus([table, other], date(2026, 12, 23)), [])

    def test_mixed_unit_rejected(self):
        self.registry["speed"][0]["unit"] = "×"
        with self.assertRaisesRegex(ValueError, "Durée"):
            validate_pair(self.registry)
