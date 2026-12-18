import sys
import unittest
import xml.dom.minidom
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
import comun as c  # noqa: E402


class TestFiguras(unittest.TestCase):
    def test_svg_bien_formados(self):
        archivos = list((RAIZ / "assets").rglob("*.svg"))
        self.assertEqual(len(archivos), 63)
        for a in archivos:
            xml.dom.minidom.parse(str(a))

    def test_una_tarjeta_por_modulo(self):
        for n in range(1, 61):
            self.assertTrue((RAIZ / "assets" / "modulos" / f"modulo-{n:02d}.svg").is_file())

    def test_accesibles(self):
        for a in (RAIZ / "assets").rglob("*.svg"):
            t = a.read_text(encoding="utf-8")
            self.assertIn("<title>", t, a.name)
            self.assertIn("<desc>", t, a.name)


if __name__ == "__main__":
    unittest.main()
