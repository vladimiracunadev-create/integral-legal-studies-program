import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import comun as c  # noqa: E402


class TestPlan(unittest.TestCase):
    def setUp(self):
        self.filas = c.leer_plan()
        self.mods = c.modulos(self.filas)

    def test_cifras(self):
        self.assertEqual(len(self.filas), 1200)
        self.assertEqual(len(self.mods), 60)

    def test_numeracion_continua(self):
        self.assertEqual([f["clase"] for f in self.filas], list(range(1, 1201)))

    def test_veinte_por_modulo_con_mismas_etapas(self):
        base = [k["etapa"] for k in self.mods[0][2]]
        for n, _, clases in self.mods:
            self.assertEqual(len(clases), 20, n)
            self.assertEqual([k["etapa"] for k in clases], base, n)

    def test_bloques_cubren_todos_los_modulos(self):
        for n in range(1, 61):
            self.assertIn(c.bloque_de(n)[0], "ABCDEFG")
        with self.assertRaises(ValueError):
            c.bloque_de(61)

    def test_estado_por_defecto(self):
        self.assertEqual(c.estado_de(1, {}), "planificada")
        self.assertEqual(c.estado_de(1, {"1": "borrador"}), "borrador")


if __name__ == "__main__":
    unittest.main()
