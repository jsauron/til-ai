import unittest
from datetime import date

from scripts.drive_sync import daily_review
from scripts.render import edition_summary
from scripts.comparisons import status


class DailyContract(unittest.TestCase):
    def setUp(self):
        self.day = date(2026, 12, 23)
        self.old = dict(checked="2026-12-22", prices=[["P","M",2,10]], links={"P":"https://p.org"},
                        panels={k:dict(source="https://test.org/"+k, rows=[["A",20,0]])
                                for k in ["rag","llm","adaptation","agi"]},
                        verified=dict.fromkeys(["P","rag","llm","adaptation","agi"], "2026-12-22"))
        self.study = dict(url="https://lab.org", protocol="speed ×", rows=[["A",2],["B",1]],
                          date="2024-05-13", checked="2026-12-22")
        self.registry = {"speed":[self.study]}
        self.entry = dict(source=self.study["url"],protocol=self.study["protocol"],
                          rows=self.study["rows"], date=self.study["date"],verified=str(self.day))

    def review(self, entries):
        return daily_review(self.old, self.registry, {"benchmarks":entries}, self.day)

    def test_review_keeps_original_date(self):
        _, registry = self.review([self.entry])
        study = registry["speed"][0]
        self.assertEqual(study["checked"], str(self.day))
        self.assertEqual(study["date"], "2024-05-13")
        self.assertEqual(status(study["checked"], self.day, study["date"]), "Historique")
        self.assertEqual(self.study["checked"], "2026-12-22")

    def test_missing_review_never_refreshes(self):
        current, registry = self.review([])
        self.assertEqual(self.registry, registry)
        self.assertEqual(current["verified"], self.old["verified"])

    def test_partial_review_and_compact_panel(self):
        current, _ = self.review([dict(source="https://test.org/rag",rows=[["A",20,0]],
                                      verified=str(self.day))])
        self.assertEqual(current["verified"]["rag"], str(self.day))
        self.assertEqual(current["verified"]["agi"], "2026-12-22")

    def test_ambiguous_review_fails(self):
        for changes in (dict(date=str(self.day)),dict(verified="2026-12-22"),dict(protocol="tokens/s"),
                        dict(rows=[["A",2]]),dict(rows=[["A",2],["B",True]])):
            with self.assertRaises(ValueError):
                self.review([self.entry | changes])
        with self.assertRaises(ValueError):
            self.review([self.entry,self.entry])

    def test_summary_is_consistent(self):
        digest = "# Veille\n\n## À retenir\n\n- A\n- B\n\n## Sources\n- C"
        self.assertEqual(edition_summary(digest, "", [], ["A","B"]), ["A","B"])
        with self.assertRaises(ValueError):
            edition_summary(digest, "", [], ["C"])

    def test_legacy_formats(self):
        for prefix in ["- ", "* ", "1. ", "1) "]:
            self.assertEqual(edition_summary("", prefix+"Décision", []), ["Décision"])
        self.assertEqual(edition_summary("Texte","", [{"title":"Titre"}]), ["Titre"])

    def test_drive_rejects_ambiguous_or_wrong_files(self):
        from unittest.mock import Mock, patch
        from scripts.drive_sync import fetch
        item = dict(id="sample", mimeType="application/json")
        with patch.dict("os.environ", DRIVE_FOLDER="test_folder"):
            for listing in (dict(files=[item, item]), dict(files=[item], nextPageToken="more"),
                            dict(files=[dict(item, mimeType="text/plain")])):
                read = Mock(return_value=listing)
                with self.assertRaises(ValueError):
                    fetch(str(self.day), read)
                self.assertEqual(read.call_count, 1)
            read = Mock(side_effect=[dict(files=[item]), {"publish":False}])
            self.assertEqual(fetch(str(self.day), read), {"publish":False})
            read.assert_called_with("/sample", alt="media")
