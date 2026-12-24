"""Contrat commun aux éditions locales et à l'import Drive."""

import json
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from xml.etree import ElementTree

from experiments.test_labs import TestLabs as TestLabs
from scripts.lab_charts import lab_panels
from scripts.render import dashboard

ROOT = Path(__file__).resolve().parents[1]


class LabPublication(unittest.TestCase):
    def test_daily_refresh_preserves_experiments(self):
        history = json.loads((ROOT / "data/seen.json").read_text())["history"]
        date = json.loads((ROOT / "data/comparisons.json").read_text())["checked"]
        now = datetime.fromisoformat(date + "T06:00:00Z")
        lines, assets = lab_panels(ROOT)
        self.assertEqual(len(assets), 2)
        for instant in (now, now + timedelta(days=1)):
            output = dashboard(ROOT, history, instant)
            readme = output[ROOT / "README.md"]
            self.assertEqual(readme.count("## Applied AI Lab"), 1)
            self.assertIn("\n".join(lines), readme)
            self.assertIn("## Classements IA", readme)
            self.assertIn("## Bulletins", readme)
            for path, svg in assets.items():
                self.assertEqual(output[path], svg)
                self.assertEqual(path.read_text(), svg)
                self.assertEqual(readme.count(str(path.relative_to(ROOT))), 1)
                self.assertEqual(ElementTree.fromstring(svg).tag, "{http://www.w3.org/2000/svg}svg")
