"""Test voor buggy.py: het script moet draaien zonder NameError (json import)."""
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "buggy.py"


class BuggyTest(unittest.TestCase):
    def test_script_draait_en_print_naam(self):
        result = subprocess.run(
            [sys.executable, "-I", str(SCRIPT)],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("NameError", result.stderr)
        self.assertEqual(result.stdout.strip(), "Eris")


if __name__ == "__main__":
    unittest.main()
