import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "web"))
import preparar as p  # noqa: E402


class TestWeb(unittest.TestCase):
    def test_alerta_se_convierte(self):
        out = p.convertir("> [!NOTE]\n> hola\n\nfin", "docs/x.md")
        self.assertIn("!!! note", out)
        self.assertIn("    hola", out)

    def test_enlace_a_readme_raiz_va_a_index(self):
        self.assertEqual(p.reescribir_enlace("../README.md", "docs/x.md"), "../index.md")

    def test_enlace_a_csv_va_a_github(self):
        r = p.reescribir_enlace("../curriculum/plan_1200_clases.csv", "docs/x.md")
        self.assertTrue(r.startswith("https://github.com/"))

    def test_enlace_externo_intacto(self):
        self.assertEqual(p.reescribir_enlace("https://www.bcn.cl/leychile", "docs/x.md"), "https://www.bcn.cl/leychile")

    def test_codigo_no_se_toca(self):
        t = "```\n[a](../README.md)\n```"
        self.assertEqual(p.convertir(t, "docs/x.md"), t)


if __name__ == "__main__":
    unittest.main()
