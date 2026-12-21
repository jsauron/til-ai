import unittest
from collections import Counter
from datetime import UTC, datetime, timedelta
from pathlib import Path

from scripts.feeds import canonical_url, clean_text, parse_date, parse_entries
from scripts.main import load
from scripts.models import Article
from scripts.rank import rank_articles
from scripts.render import digest, svg_chart
from scripts.summarize import fallback

ROOT = Path(__file__).resolve().parents[1]
NOW = datetime(2026, 12, 21, 6, tzinfo=UTC)


class PipelineTests(unittest.TestCase):
    def article(self, url: str, title: str) -> Article:
        return Article(url, title, url, "Test", "synthetic", NOW, "RAG evaluation", 4)

    def test_normalization(self):
        self.assertEqual(canonical_url("https://example.org/x?utm_source=a#ref"),
                         "https://example.org/x")
        self.assertEqual(canonical_url("javascript:alert(1)"), "")
        self.assertEqual(clean_text("<b>Hi</b><script>hidden</script>"), "Hi")
        self.assertEqual(parse_date("2026-12-21T06:00:00Z"), NOW)

    def test_rank_dedupe_exclusion(self):
        items = [self.article("https://example.org/a", "RAG technique"),
                 self.article("https://example.org/a", "RAG technique"),
                 self.article("https://example.org/b", "crypto exchange LLM")]
        ranked = rank_articles(items, load(ROOT / "config.yaml"), set(),
                               NOW - timedelta(hours=36), NOW)
        self.assertEqual(len(ranked), 1)
        self.assertIn("rag", ranked[0].tags)

    def test_seen(self):
        article = self.article("https://example.org/seen", "RAG technique")
        self.assertEqual(rank_articles([article], load(ROOT / "config.yaml"), {article.url},
                                      NOW - timedelta(hours=36), NOW), [])

    def test_render_without_summary(self):
        article = self.article("https://example.org/a", "RAG technique")
        text = digest("2026-12-21", fallback([article], 8), [article],
                      "links-only", "fr", {"Test": "ok"})
        self.assertIn("https://example.org/a", text)
        self.assertNotIn("Engineering takeaway", text)
        self.assertIn("links-only", text)

    def test_svg(self):
        self.assertIn("&lt;test&gt;", svg_chart(Counter({"<test>": 1}), "Example"))

    def test_feed_fixture(self):
        try:
            import feedparser  # noqa: F401
        except ModuleNotFoundError:
            self.skipTest("feedparser unavailable in offline environment")
        source = {"name": "Fixture", "type": "synthetic"}
        entries = parse_entries((ROOT / "tests/fixtures/sample.xml").read_bytes(), source)
        self.assertEqual(len(entries), 3)
        self.assertEqual(entries[0].url, "https://example.org/rag")


if __name__ == "__main__":
    unittest.main()
