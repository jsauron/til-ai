import json
import unittest
from copy import deepcopy
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.comparisons import comparisons
from scripts.references import CURRENT, ROOT, reviewed


class ReviewTests(unittest.TestCase):
    def setUp(self) -> None:
        self.old = json.loads((ROOT / CURRENT).read_text())
        self.old["checked"] = "2025-01-01"
        self.old["verified"] = dict.fromkeys(self.old["verified"], "2025-01-01")
        self.day = date(2025, 1, 2)
        self.new = deepcopy(self.old)

    def test_partial_review(self) -> None:
        self.new["prices"][0][2] += 1
        provider = self.new["prices"][0][0]
        with self.assertRaises(ValueError):
            reviewed(self.old, self.new, self.day, set())
        result = reviewed(self.old, self.new, self.day, {provider})
        self.assertEqual(result["verified"][provider], "2025-01-02")
        self.assertEqual(result["verified"]["agi"], "2025-01-01")
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "data").mkdir()
            (root / CURRENT).write_text(json.dumps(result))
            lines, _ = comparisons(root)
            self.assertIn("2025-01-01 · à revérifier", "\n".join(lines))

    def test_no_overwrite(self) -> None:
        with self.assertRaises(ValueError):
            reviewed(self.old, self.new, date(2025, 1, 1), set())

    def test_invalid_price(self) -> None:
        self.new["prices"][0][2] = -1
        with self.assertRaises(ValueError):
            reviewed(self.old, self.new, self.day, set(self.old["verified"]))

    def test_stale_graph(self) -> None:
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "data").mkdir()
            self.new["checked"] = "2025-01-02"
            self.new["panels"]["agi"]["rows"][0][1] = 12.34
            (root / CURRENT).write_text(json.dumps(self.new))
            lines, assets = comparisons(root)
            path = Path("assets/comparaison-agi.svg")
            self.assertIn(root / path, assets)
            self.assertIn("Historique · 2025-01-01", "\n".join(lines))
            self.assertIn("12,3", "\n".join(lines))

    def test_single_study_survives_next_review(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "data").mkdir()
            (root / CURRENT).write_text(json.dumps(self.old))
            study = dict(lab="Lab", url="https://example.org", title="Code",
                         date="2025-01-01", checked="2025-01-01", protocol="Test",
                         rows=[["A", 30], ["B", 50]])
            (root / "data/benchmarks.json").write_text(json.dumps({"coding": [study]}))
            lines, assets = comparisons(root)
            self.assertIn("Indicatif · 2025-01-01", "\n".join(lines))
            self.old["checked"] = "2025-01-02"
            (root / CURRENT).write_text(json.dumps(self.old))
            lines, updated = comparisons(root)
            self.assertIn("[Code](#code) | B **50,0** | A **30,0** | — | ⚪ Historique", "\n".join(lines))
            path = root / "assets/comparaison-coding-etude.svg"
            self.assertEqual(assets[path], updated[path])

    def test_freshness_boundaries(self):
        from scripts.comparisons import status
        from datetime import timedelta
        today = str(self.day)
        self.assertEqual(status(today, self.day, str(self.day - timedelta(days=90))), "Indicatif")
        self.assertEqual(status(today, self.day, str(self.day - timedelta(days=91))), "Historique")
        self.assertEqual(status(today, self.day), "Historique")
        self.assertEqual(status(today, self.day, live=True), "Indicatif")
        self.assertEqual(status("2025-01-01", self.day, live=True), "Historique")

    def test_markers_in_both_views(self):
        from scripts.comparisons import MARKERS
        text = "\n".join(comparisons(ROOT)[0])
        table, details = text.split("## Modèles et coûts")
        for level, marker in MARKERS.items():
            count = table.count(f"| {marker} {level} · ")
            self.assertEqual(count, details.count(f"{marker} **{level}** · Dernier contrôle"))
        self.assertNotIn("en jaune", text)
        self.assertIn("🔢 Simulation", table)
        if "### Vitesse" in details:
            self.assertIn("× |", details.split("### Vitesse")[1])

    def test_old_protocol_does_not_block_consensus(self):
        from scripts.comparisons import consensus
        one = dict(lab="A", url="https://a.org", date="2025-01-01", checked=str(self.day),
                   protocol="v2", rows=[["x", 80], ["y", 85]])
        two = dict(one, lab="B", url="https://b.org", rows=[["x", 82], ["y", 87]])
        old = dict(two, date="2023-01-01", protocol="v1", lab="C", url="https://c.org")
        self.assertEqual(consensus([old, one, two], self.day)[0][1], 81)
        self.assertFalse(consensus([one, dict(two, url="https://www.a.org")], self.day))

    def test_consolidated_speed_keeps_unit(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "data").mkdir()
            (root / CURRENT).write_text(json.dumps(self.old))
            first = dict(lab="A", url="https://a.org", title="Vitesse", date="2025-01-01",
                         checked="2025-01-01", protocol="relative", rows=[["X",2],["Y",1]])
            second = dict(first, lab="B", url="https://b.org")
            (root / "data/benchmarks.json").write_text(json.dumps({"speed":[first, second]}))
            lines, assets = comparisons(root)
            self.assertIn("🟢 Consolidé · 2025-01-01", "\n".join(lines))
            self.assertIn("× · 2 études", assets[root / "assets/comparaison-speed-moyenne.svg"])
