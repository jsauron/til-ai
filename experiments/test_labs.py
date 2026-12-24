"""Contrôles indépendants des classements, annotations et mesures publiées."""

import json
import math
import unittest

from experiments import run_labs as labs


class TestLabs(unittest.TestCase):
    def test_annotations(self):
        corpus, cases = labs.load_cases()
        self.assertEqual((len(corpus), len(cases)), (15, 24))
        self.assertEqual(len({tuple(q) for q, _ in cases}), 24)
        self.assertEqual(sum(len(spans) for _, spans in cases), 33)
        self.assertEqual(sum(len(spans) == 2 for _, spans in cases), 9)
        self.assertEqual({key for _, spans in cases for key in spans}, set(corpus))

    def test_source_provenance(self):
        entries = labs.snapshot()
        self.assertEqual(
            {e["edition"] for e in entries.values()}, {"2026-12-21", "2026-12-22", "2026-12-23"}
        )
        urls = [url for e in entries.values() for url in e["urls"]]
        self.assertEqual(len(urls), len(set(urls)))
        self.assertEqual(len(urls), 17)
        for change in (
            {"urls": ["Source directe"]},
            {"urls": entries["aicc"]["urls"]},
            {"paragraphs": entries["aicc"]["paragraphs"]},
            {"edition": "2026-12-23"},
        ):
            with self.assertRaises(ValueError):
                labs.verify_source(entries["knit"] | change)

    def test_top_k_counts_duplicate_parents_only_once(self):
        actual = labs.metrics(["a", "a", "b", "c"], {"a", "b", "c"})
        self.assertAlmostEqual(actual["recall"], 2 / 3)
        self.assertEqual(actual["mrr"], 1)
        self.assertAlmostEqual(actual["ndcg"], 1.5 / (1.5 + 1 / math.log2(3)))
        self.assertEqual(labs.metrics(["x", "y", "b"], {"b"})["mrr"], 1 / 3)
        self.assertEqual(labs.metrics([], {"x"}), dict(recall=0, mrr=0, ndcg=0))

    def test_bm25_and_rrf(self):
        self.assertEqual(labs.bm25({"a": ["x"], "b": ["x", "y"]}, ["x"]), ["a", "b"])
        result = labs.fusion(["a", "b"], ["c", "b"])
        self.assertAlmostEqual(result["b"], 2 / 62)
        self.assertEqual(labs.rank(result), ["b", "a", "c"])
        self.assertEqual(labs.rank({"a": 0, "b": -1}), [])

    def test_lsa(self):
        pairs = labs.eigenpairs([[2, 1], [1, 2]])
        for (value, (x, y)), expected in zip(pairs, [3, 1], strict=True):
            self.assertAlmostEqual(value, expected)
            self.assertAlmostEqual(2 * x + y, value * x)
            self.assertAlmostEqual(x + 2 * y, value * y)
        index = {"a": ["train", "gare"], "b": ["transports", "gare"], "c": ["logiciel"]}
        rank = labs.lsa_ranker(index, dimensions=2)
        self.assertEqual(set(rank(["train"])), {"a", "b"})
        self.assertEqual(rank(["inconnu"]), [])

    def test_lexical_reranker_prefers_pair_in_order(self):
        result = labs.rerank({"a": ["y", "x"], "b": ["x", "y"]}, ["x", "y"], {"a": 1, "b": 1})
        self.assertEqual(result, ["b", "a"])

    def test_overlap_and_boundaries(self):
        words = list(range(labs.WINDOW + 3))
        self.assertEqual(len(list(labs.windows(words[: labs.WINDOW], 10))), 1)
        self.assertFalse(any(labs.contains(p, words[-5:]) for p in labs.windows(words)))
        self.assertTrue(any(labs.contains(p, words[-5:]) for p in labs.windows(words, 10)))
        self.assertEqual(
            list(labs.split_doc(["alpha beta", "gamma"], "section")), [["alpha", "beta"], ["gamma"]]
        )

    def test_committed_reports(self):
        for path, report in labs.reports():
            self.assertEqual(json.loads(path.read_text(encoding="utf-8")), report)
            for row in report["rows"]:
                if "coverage" in row:
                    self.assertLessEqual(row["coverage"], row["recall"])


if __name__ == "__main__":
    unittest.main()
