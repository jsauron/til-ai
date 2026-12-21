import unittest
from datetime import date, timedelta

from scripts.priority import points, selection

DAY = date(2026, 12, 21)


def story(key: str, age: int = 0, **changes) -> dict:
    return {"title": key, "url": "https://example.org/" + key, "source": key,
            "date": (DAY - timedelta(days=age)).isoformat(), "score": 85,
            "tags": ["rag"], "evidence": "Preprint", **changes}


class PriorityTests(unittest.TestCase):
    def test_example_and_tag_stuffing(self) -> None:
        self.assertEqual(points(story("a", 2), DAY), (34, 28, 20, 7))
        self.assertEqual(points(story("a", tags=["agi"]), DAY),
                         points(story("a", tags=["agi", "rag", "agents"]), DAY))

    def test_window(self) -> None:
        top, _ = selection([story(str(n), n) for n in (-1, 0, 29, 30)], DAY)
        self.assertEqual([x["title"] for x in top], ["0", "29"])

    def test_ties_and_limit(self) -> None:
        rows = [story(str(i)) for i in range(13)]
        top, audit = selection(rows, DAY)
        self.assertEqual(len(top), 10)
        self.assertEqual((top, audit), selection(rows[::-1], DAY))
        self.assertIn("Below cut", audit)

    def test_groups_and_events(self) -> None:
        rows = [story("a", source="Google"), story("b", source="Google DeepMind"),
                story("c", source="Google"), story("d", event_id="launch"),
                story("e", event_id="launch")]
        top, audit = selection(rows, DAY)
        self.assertEqual([x["title"] for x in top], ["a", "b", "d"])
        self.assertIn("Source limit", audit)
        self.assertIn("Same event", audit)

    def test_bad_impact(self) -> None:
        for score in (-1, 101, float("nan"), True):
            with self.assertRaises(ValueError):
                points(story("a", score=score), DAY)

    def test_evidence(self) -> None:
        top, _ = selection([story("a", evidence="Opinion"), story("b")], DAY)
        self.assertEqual(top[0]["title"], "b")
