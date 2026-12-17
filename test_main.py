# SPDX-License-Identifier: MIT
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import main


class EntryTest(unittest.TestCase):
    def test_one_sentence_within_limit(self):
        self.assertGreater(len(main.ENTRY), 0)
        self.assertLessEqual(len(main.ENTRY), 280)
        self.assertEqual(main.ENTRY.count("."), 1)
        self.assertTrue(main.ENTRY.endswith("."))

    def test_names_culprit_and_secret(self):
        self.assertIn("Grandma Rosa who took", main.ENTRY)
        self.assertIn("last slice", main.ENTRY)

    def test_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch.dict(os.environ, {"MAKEFUN_OUTPUT_DIR": tmp}):
                main.main()
            text = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(text.strip(), main.ENTRY)


if __name__ == "__main__":
    unittest.main()
