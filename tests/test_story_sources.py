import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

from scripts.drive_sync import prepare
from scripts.publish import validate
from scripts.story_sources import repair_shifted_digest, validate_sources

ROOT = Path(__file__).resolve().parents[1]
STORY = {
    "title": "Exemple", "source": "Journal", "url": "https://example.org/a",
    "entities": ["Société", "Équipe"], "tags": ["agents", "business"],
    "published_at": "2026-12-23T15:15:00Z", "date": "2026-12-23",
}
SHIFTED = """# Bulletin du 2026-12-24

### Exemple

[Journal](https://example.org/a) · Presse · 15:15 UTC · [Source directe](Mesurer le délai.)

Société,Équipe

**À tester** — La société a publié un rapport.

`agents` `business`
"""


class StorySources(unittest.TestCase):
    def test_archive(self):
        for path in [*(ROOT / "digests").rglob("*.md"), *(ROOT / "docs").glob("brief-*.md")]:
            with self.subTest(path=path):
                validate_sources(path.read_text())

    def test_known_shift_keeps_canonical_source_and_text(self):
        fixed = repair_shifted_digest(SHIFTED, [STORY])
        self.assertIn("UTC\n\nLa société a publié un rapport.\n\n**À tester** — Mesurer le délai.", fixed)
        self.assertNotIn("Source directe", fixed)
        self.assertIn(STORY["url"], fixed)
        self.assertEqual(repair_shifted_digest(fixed, [STORY]), fixed)
        validate_sources(fixed)

    def test_ambiguous_blocks_must_fail(self):
        for changed in ("title", "source", "url", "tags", "entities"):
            row = STORY | {changed: ["different"] if changed in ("tags", "entities") else "different"}
            self.assertEqual(repair_shifted_digest(SHIFTED, [row]), SHIFTED)
        self.assertEqual(repair_shifted_digest(SHIFTED * 2, [STORY]), SHIFTED * 2)
        valid = SHIFTED.replace("Mesurer le délai.", "https://example.org/source")
        self.assertEqual(repair_shifted_digest(valid, [STORY]), valid)

    def test_invalid_links_block_both_documents_before_publication(self):
        url = STORY["url"]
        clean = f"2026-12-24 [Journal]({url})"
        log = {"cutoff": "2026-12-24T06:00:00Z", "queries": {"ai": ["example.org"]},
               "candidates": [url]}
        for docs in ((clean, SHIFTED), (SHIFTED, clean)):
            with self.assertRaisesRegex(ValueError, "Lien de source"):
                validate({"history": [], "urls": []}, {"history": [STORY], "urls": [url]},
                         log, date(2026, 12, 24), *docs)

    def test_drive_checks_repaired_edition_before_writing(self):
        payload = dict(schema="til-ai.daily.v1", day="2026-12-24", publish=True,
                       stories=[STORY | {"score": 75, "evidence": "Reported"}],
                       digest_md=SHIFTED, brief_md="2026-12-24 " + STORY["url"],
                       cutoff="2026-12-24T06:00:00Z", checks={"scope": "Presse",
                       "queries": {"ai": ["example.org"]}, "candidates": [STORY["url"]]})
        with patch("scripts.drive_sync.load", side_effect=[{"history": [], "urls": []}, {}]), \
                patch("scripts.drive_sync.validate", side_effect=ValueError("stop")) as gate, \
                patch("scripts.drive_sync.save") as save, patch("builtins.print"):
            with self.assertRaisesRegex(ValueError, "stop"):
                prepare(date(2026, 12, 24), payload)
            self.assertEqual(gate.call_args.args[4], repair_shifted_digest(SHIFTED, [STORY]))
            save.assert_not_called()

    def test_targets(self):
        validate_sources("[Note](../docs/x.md#note) · [Archive](#archive)")
        for bad in ("", "http://example.org", "https://", "https://user@example.org",
                    "https://a.org/a b", "https://a.org:bad", "https://[", "local.md"):
            with self.assertRaises(ValueError):
                validate_sources(f"[Source directe]({bad})")
