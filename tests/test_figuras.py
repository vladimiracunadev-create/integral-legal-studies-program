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
        archivos = [a for a in archivos if "clases" not in a.relative_to(RAIZ / "assets").parts[:1]]
        self.assertEqual(len(archivos), 4 + 2 * len(c.modulos(c.leer_plan())) + 2 * len(c.leer_temario()[0]))
        for a in archivos:
            xml.dom.minidom.parse(str(a))

    def test_recorrido_por_modulo_y_figuras_por_bloque(self):
        for n, _, _ in c.modulos(c.leer_plan()):
            self.assertTrue((RAIZ / "assets" / "modulos" / f"modulo-{n:02d}-recorrido.svg").is_file())
        for b in c.leer_temario()[0]:
            for s in ("mapa", "clases"):
                self.assertTrue((RAIZ / "assets" / "bloques" / f"{b['letra']}-{s}.svg").is_file())

    def test_una_tarjeta_por_modulo(self):
        for n, _, _ in c.modulos(c.leer_plan()):
            self.assertTrue((RAIZ / "assets" / "modulos" / f"modulo-{n:02d}.svg").is_file())

    def test_accesibles(self):
        for a in (RAIZ / "assets").rglob("*.svg"):
            t = a.read_text(encoding="utf-8")
            self.assertIn("<title>", t, a.name)
            self.assertIn("<desc>", t, a.name)


if __name__ == "__main__":
    unittest.main()
