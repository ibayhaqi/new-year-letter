import os
import subprocess
import sys
import tempfile
import unittest

EXPECTED = """Dear Ms. Lee,

I rewrote this twice, so sorry if it still sounds awkward. I keep thinking about the day I read my paragraph out loud and got stuck on the word "necessary." Everyone went quiet, and you did not say the word for me. You just tapped your pencil twice, like take your time, and waited. I finished it. My hands were still shaking, but I finished it.

Since then I have volunteered to read first twice. Only twice, but before that it was never.

Thank you for waiting instead of helping too fast. I hope next year your new class laughs at your jokes the first time, and your tea is still warm when you finally get to drink it.

Happy New Year, Ms. Lee.

— Daniel, second row, by the window"""


def run_entry(tmpdir):
    out = os.path.join(tmpdir, "entry.txt")
    result = subprocess.run(
        [sys.executable, os.path.join(os.path.dirname(__file__), "..", "main.py"), out],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    with open(out, encoding="utf-8") as f:
        return f.read()


class TestEntry(unittest.TestCase):
    def test_entry_matches_expected(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            content = run_entry(tmpdir)
        self.assertEqual(content, EXPECTED + "\n")

    def test_gate_character_count(self):
        # Gate from the official kit RULES.txt: UTF-8 text of 1 to 1000
        # characters, not only white space.
        self.assertEqual(len(EXPECTED), 699)
        self.assertTrue(1 <= len(EXPECTED) <= 1000)
        self.assertTrue(EXPECTED.strip())

    def test_student_letter_beats(self):
        lowered = EXPECTED.lower()
        # Plainly a New Year letter from a student to a teacher.
        self.assertIn("dear ms. lee", lowered)
        self.assertIn("happy new year", lowered)
        # Specific remembered moment and concrete consequence.
        self.assertIn("necessary", lowered)
        self.assertIn("tapped your pencil twice", lowered)
        self.assertIn("only twice, but before that it was never", lowered)
        # No generic card-company blessings or flattery.
        for worn in ("health and happiness", "best teacher ever", "wishing you all the best"):
            self.assertNotIn(worn, lowered)

    def test_utf8_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            content = run_entry(tmpdir)
        self.assertEqual(content.encode("utf-8").decode("utf-8"), content)


if __name__ == "__main__":
    unittest.main()
