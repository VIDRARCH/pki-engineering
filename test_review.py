import unittest
import json
from pathlib import Path
from review import review, report


class Tests(unittest.TestCase):
    def test_sample(self):
        rows = json.loads(Path("sample.json").read_text())
        self.assertEqual([item[1] for item in review(rows)], ['Review', 'Review', 'Clear', 'Unknown'])

    def test_invalid(self):
        for value in ([], {}, [None], [{}]):
            with self.assertRaises((ValueError, KeyError)):
                review(value)

    def test_escaping(self):
        self.assertIn("&lt;img", report([("<img>", "Unknown", "A&B")]))

    def test_boundary(self):
        r = dict(alias="a",as_of="2026-01-01",expires="2026-01-31")
        self.assertEqual(review([r])[0][1],"Review")
        self.assertEqual(review([dict(r,expires="2026-02-01")])[0][1],"Clear")
