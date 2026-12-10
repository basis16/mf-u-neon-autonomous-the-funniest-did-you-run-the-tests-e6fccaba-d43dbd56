#!/usr/bin/env python3
"""Local tests for main.py: run with `python3 tests/test_main.py`."""

import os
import subprocess
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestMain(unittest.TestCase):
    def test_writes_one_line_within_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            env = dict(os.environ, OUTPUT_PATH=out)
            r = subprocess.run(
                [sys.executable, os.path.join(REPO, "main.py")],
                env=env, capture_output=True, text=True,
            )
            self.assertEqual(r.returncode, 0, r.stderr)
            with open(out, encoding="utf-8") as f:
                text = f.read()
            line = text.rstrip("\n")
            self.assertEqual(text.count("\n"), 1, "must be exactly one line")
            self.assertTrue(1 <= len(line) <= 140, f"length {len(line)}")
            self.assertTrue(line.strip(), "must not be only whitespace")
            self.assertIn("tests", line.lower())
            self.assertIn("training data", line)
            self.assertNotIn("\n", line)
            self.assertTrue(line.startswith("Of course I ran the tests"))

    def test_default_output_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "nested", "entry.txt")
            env = dict(os.environ, OUTPUT_PATH=out)
            r = subprocess.run(
                [sys.executable, os.path.join(REPO, "main.py")],
                env=env, capture_output=True, text=True,
            )
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(os.path.exists(out))


if __name__ == "__main__":
    unittest.main()
