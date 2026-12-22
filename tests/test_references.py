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
            self.assertIn("[Code](#code) | B **50,0** | A **30,0** | — | Historique", "\n".join(lines))
            path = root / "assets/comparaison-coding-etude.svg"
            self.assertEqual(assets[path], updated[path])
