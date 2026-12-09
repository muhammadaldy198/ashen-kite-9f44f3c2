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
        return ENTRY.read_bytes().decode("utf-8")

    def test_length_and_single_line(self):
        text = self.run_main()
        self.assertTrue(1 <= len(text) <= 180, len(text))
        self.assertNotIn("\n", text)

    def test_one_exact_price_no_range(self):
        text = self.run_main()
        self.assertEqual(text.count("$57.93"), 1)
        self.assertNotRegex(text.lower(), r"\d\s*[-–]\s*\$?\d|between|\bor\b|maybe|could|might")

    def test_forward_call_below_spot(self):
        text = self.run_main()
        m = re.match(r"Next-24h SOL low: \$(\d+\.\d{2})\.", text)
        self.assertIsNotNone(m, "line must lead with the next-24h low call")
        call = float(m.group(1))
        self.assertLess(call, 60.19)  # below spot at call time
        self.assertLess(call, 58.54)  # a new low, not the already-printed Dec 8 wick
        self.assertAlmostEqual(call, round(60.19 - 2.26, 2))  # rationale arithmetic holds

    def test_deterministic(self):
        self.assertEqual(self.run_main(), self.run_main())
        self.assertEqual(self.run_main(), main.LINE)

    def test_no_network_imports(self):
        src = Path(main.__file__).read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"import\s+(socket|urllib|requests|http)", src))


if __name__ == "__main__":
    unittest.main()
