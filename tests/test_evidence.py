import json
import re
import unittest
from pathlib import Path

from scripts.evidence import audit_state, build

ROOT = Path(__file__).resolve().parents[1]


class EvidenceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.history = json.loads((ROOT / "data/seen.json").read_text())["history"]

    def test_graph(self) -> None:
        outputs = build(ROOT, self.history)
        self.assertEqual(outputs, build(ROOT, self.history))
        graph = json.loads(outputs[ROOT / "data/graph.json"])
        for source, kind, target in graph["edges"]:
            self.assertIn(source, graph["nodes"])
            self.assertEqual(graph["nodes"][target]["kind"], kind)

    def test_duplicate(self) -> None:
        with self.assertRaisesRegex(ValueError, "Repeated publication"):
            build(ROOT, [{"url": "https://example.org"}] * 2)

    def test_missing_search(self) -> None:
        self.assertNotEqual(audit_state(False, 0), audit_state(True, 0))

    def test_readme_links(self) -> None:
        for link in re.findall(r"\]\(([^)]+)\)", (ROOT / "README.md").read_text()):
            if not link.startswith(("#", "http", "<http")):
                self.assertTrue((ROOT / link.split("#")[0]).exists(), link)
