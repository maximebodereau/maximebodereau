import json
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from check import check, evaluate


class Policies(unittest.TestCase):
    def setUp(self):
        self.rows = json.loads(Path("examples/cases.json").read_text())

    def test_examples(self):
        with redirect_stdout(StringIO()):
            self.assertEqual(check(self.rows), 0)
        self.assertEqual([r["id"] for r in self.rows if
                          len(set(evaluate(r["kind"], r["facts"]))) == 2],
                         ["R3", "S3", "I3", "I4"])

    def test_mismatch(self):
        self.rows[0]["expected"] = False
        with redirect_stdout(StringIO()):
            self.assertEqual(check(self.rows), 1)

    def test_invalid(self):
        for rows in ([], self.rows * 2, [{}]):
            with redirect_stdout(StringIO()), self.assertRaises(ValueError):
                check(rows)
        for value in (None, 1, "false"):
            with self.assertRaises(ValueError):
                evaluate("status", {"color": value, "cue": True})
        with self.assertRaises(ValueError):
            evaluate("selection", {"before": -1, "after": 1, "sameId": True})
