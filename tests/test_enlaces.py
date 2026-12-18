import subprocess
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


class TestEnlaces(unittest.TestCase):
    def test_validacion_completa(self):
        r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "validar.py")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
