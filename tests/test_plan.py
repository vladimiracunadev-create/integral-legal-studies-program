import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import comun as c  # noqa: E402


class TestPlan(unittest.TestCase):
    def setUp(self):
        self.filas = c.leer_plan()
        self.mods = c.modulos(self.filas)

    def test_hay_plan(self):
        self.assertGreater(len(self.filas), 1000)
        self.assertGreater(len(self.mods), 60)

    def test_numeracion_continua(self):
        for n, _, clases in c.modulos(self.filas):
            self.assertEqual([f["clase"] for f in clases], [f"{n:02d}-{i:02d}" for i in range(1, len(clases) + 1)])

    def test_cada_modulo_termina_con_tres_clases_de_cierre(self):
        for n, _, clases in self.mods:
            self.assertEqual([k["tipo"] for k in clases[-3:]], ["cierre"] * 3, n)
            self.assertEqual([k["titulo"] for k in clases[-3:]], list(c.CIERRE), n)

    def test_los_modulos_tienen_tamano_variable(self):
        self.assertGreater(len({len(cl) for _, _, cl in self.mods}), 5)

    def test_prerrequisitos_apuntan_atras(self):
        _, tem = c.leer_temario()
        for n, m in tem.items():
            self.assertTrue(all(p < n and p in tem for p in m["prereqs"]), n)

    def test_bloques_cubren_todos_los_modulos(self):
        for n, _, _ in self.mods:
            self.assertIn(c.bloque_de(n)[0], "ABCDEFGHI")
        with self.assertRaises(ValueError):
            c.bloque_de(len(self.mods) + 1)

    def test_estado_por_defecto(self):
        self.assertEqual(c.estado_de("01-01", {}), "planificada")
        self.assertEqual(c.estado_de("01-01", {"01-01": "borrador"}), "borrador")


if __name__ == "__main__":
    unittest.main()
