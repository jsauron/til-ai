import re
import unittest
from pathlib import Path
from xml.etree import ElementTree

from scripts.comparisons import comparisons, cost, chart

ROOT = Path(__file__).resolve().parents[1]


class ComparisonTests(unittest.TestCase):
    def test_scenario(self) -> None:
        self.assertEqual(cost(2, 10), 9)
        self.assertEqual(cost(8, 40), 36)

    def test_figures(self) -> None:
        lines, assets = comparisons(ROOT)
        self.assertTrue(lines)
        for path, svg in assets.items():
            ElementTree.fromstring(svg)
            self.assertIn(path.name, "\n".join(lines))
            self.assertEqual(path.read_text(), svg)

    def test_navigation(self) -> None:
        text = (ROOT / "README.md").read_text()
        headings = {x.lower().replace(" ", "-") for x in re.findall("^##+ (.+)$", text, re.M)}
        self.assertLessEqual(set(re.findall(r"\]\(#([^)]+)", text)), headings)
        self.assertLess(text.index("## Modèles et coûts"), text.index("## Top 10"))

    def test_ranking(self):
        panel = dict(title="RAG", subtitle="Test",
                     rows=[["A", 50, 1], ["B", 45, 10], ["C", 52, 3]])
        svg = chart("rag", panel)
        self.assertLess(svg.index(">B<"), svg.index(">A<"))
        self.assertEqual(svg.count(">1.<"), 2)
        self.assertIn(">3.<", svg)

    def test_cost_order_and_ties(self):
        from scripts.comparisons import price_chart
        svg = price_chart(dict(prices=[["Z","B",3,10],["A","M",2,10],["A","N",1,14]],
                               verified={"A":"2026-12-22","Z":"2026-12-21"}, checked="2026-12-22"))
        self.assertEqual(svg.count(">1. A"), 2)
        self.assertLess(svg.index("1. A"), svg.index("3. Z"))
        self.assertIn('fill="#ffffff">2026-12-21<', svg)
        ElementTree.fromstring(svg)
