import re
import subprocess
import sys
import unittest
from pathlib import Path

import main

ENTRY = Path("/output/entry.txt")


class TestEntry(unittest.TestCase):
    def run_main(self) -> str:
        subprocess.run([sys.executable, str(Path(__file__).with_name("main.py"))], check=True)
        return ENTRY.read_text(encoding="utf-8")

    def test_writes_a_single_prediction_line(self):
        text = self.run_main()
        self.assertTrue(1 <= len(text) <= 180)
        self.assertNotIn("\n", text)
        self.assertRegex(text, r"^Next-24h SOL low: \$\d+\.\d{2}\.")

    def test_prediction_is_specific_and_unhedged(self):
        text = self.run_main()
        self.assertEqual(text.count("$57.93"), 1)
        self.assertNotRegex(text.lower(), r"\d\s*[-–]\s*\$?\d|between|\bor\b|maybe|could|might")

    def test_output_is_deterministic_and_offline(self):
        self.assertEqual(self.run_main(), self.run_main())
        source = Path(main.__file__).read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"import\s+(socket|urllib|requests|http)", source))


if __name__ == "__main__":
    unittest.main()
