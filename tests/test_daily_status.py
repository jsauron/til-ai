import json
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from scripts.status import status, ORIGIN
from scripts.comparisons import changes


class DailyTests(unittest.TestCase):
    def test_remote(self):
        day = date(2026, 12, 22)
        files = "digests/2026/12/2026-12-22.md\ndocs/brief-2026-12-22.md\ndata/releves/2026-12-22.json"
        for head, paths, expected in [('a', files, 0), ('a', '', 1),
                                     ('a', files.splitlines()[0], 1), ('b', files, 2)]:
            with patch('scripts.status.git', side_effect=[ORIGIN, ORIGIN, 'a', head, paths]):
                self.assertEqual(status(day)[0], expected)

    def test_wrong_remote(self):
        with patch('scripts.status.git', return_value='other'):
            self.assertEqual(status(date.today())[0], 2)

    def test_prices(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / 'data/releves'
            folder.mkdir(parents=True)
            data = dict(checked='2026-12-22', verified={'P':'2026-12-22'},
                        links={'P':'url'}, prices=[['P','M',2,5]])
            self.assertIn('Premier', changes(root, data)[0])
            old = dict(data, checked='2026-12-21', verified={'P':'2026-12-21'},
                       prices=[['P','M',1,5]])
            (folder/'2026-12-21.json').write_text(json.dumps(old))
            self.assertIn('1 → 2', ''.join(changes(root, data)))
            data['prices'][0][1] = 'V2'
            self.assertIn('ajouté', ''.join(changes(root, data)))
            data['verified'] = old['verified']
            self.assertIn('Aucun fournisseur', changes(root, data)[0])
