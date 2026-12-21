import re
import unittest
from pathlib import Path
from xml.etree import ElementTree

from scripts.comparisons import comparisons, cost

ROOT = Path(__file__).resolve().parents[1]


class ComparisonTests(unittest.TestCase):
    def test_scenario(self) -> None:
        self.assertEqual(cost(2, 10), 9)
        self.assertEqual(cost(8, 40), 36)

    def test_figures(self) -> None:
        lines, assets = comparisons(ROOT)
        self.assertEqual(len(assets), 4)
        for path, svg in assets.items():
            ElementTree.fromstring(svg)
            self.assertIn(path.name, "\n".join(lines))
            self.assertEqual(path.read_text(), svg)

    def test_navigation(self) -> None:
        text = (ROOT / "README.md").read_text()
        headings = {x.lower().replace(" ", "-") for x in re.findall("^##+ (.+)$", text, re.M)}
        self.assertLessEqual(set(re.findall(r"\]\(#([^)]+)", text)), headings)
        self.assertLess(text.index("## Modèles et coûts"), text.index("## Top 10"))
