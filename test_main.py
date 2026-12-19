"""Checks for the Cat's Out-of-Office entry line and writer."""

import os
import tempfile
import unittest
from unittest import mock

import main


class EntryLineTest(unittest.TestCase):
    def test_line_passes_the_gate(self):
        self.assertEqual(main.check(main.ENTRY), main.ENTRY)
        self.assertGreaterEqual(len(main.ENTRY), 1)
        self.assertLessEqual(len(main.ENTRY), 200)
        self.assertTrue(main.ENTRY.strip())

    def test_line_is_one_line_about_the_cat_in_charge(self):
        self.assertNotIn("\n", main.ENTRY)
        lowered = main.ENTRY.lower()
        self.assertIn("out of office", lowered)
        self.assertIn("vacation", lowered)
        self.assertIn("cat", lowered)

    def test_check_rejects_out_of_gate_text(self):
        with self.assertRaises(ValueError):
            main.check("")
        with self.assertRaises(ValueError):
            main.check("   ")
        with self.assertRaises(ValueError):
            main.check("x" * 201)

    def test_main_writes_the_same_bytes_twice(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            with mock.patch.dict(os.environ, {"ENTRY_OUTPUT": path}):
                self.assertEqual(main.main(), 0)
                with open(path, "rb") as handle:
                    first = handle.read()
                self.assertEqual(main.main(), 0)
                with open(path, "rb") as handle:
                    second = handle.read()
            self.assertEqual(first, second)
            self.assertEqual(first.decode("utf-8"), main.ENTRY + "\n")


if __name__ == "__main__":
    unittest.main()
