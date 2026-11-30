"""Prueba de humo sin instalar dependencias de lint."""
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[4]
SCRIPT = ROOT / ".ai/scripts/validate_markdown/validate-markdown.py"

class MarkdownValidatorSmokeTest(unittest.TestCase):
    def test_help(self):
        proc = subprocess.run([sys.executable, str(SCRIPT), "--help"], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("--runner", proc.stdout)

    def test_missing_files_fails(self):
        proc = subprocess.run([sys.executable, str(SCRIPT), "missing_file.md"], capture_output=True, text=True)
        self.assertNotEqual(proc.returncode, 0)

if __name__ == "__main__":
    unittest.main()
