import json
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import glosarios  # noqa: E402


class TestGlosarios(unittest.TestCase):
    def test_validan(self):
        self.assertEqual(glosarios.validar(), [])

    def test_clave_ordena_sin_tildes(self):
        self.assertEqual(glosarios.clave("Árbitro"), glosarios.clave("arbitro"))
        self.assertEqual(glosarios.letra("Ñandú"), "Ñ")

    def test_rechaza_numero_de_ley(self):
        self.assertTrue(glosarios.LEY_NUM.search("la Ley 20.000 dice"))
        self.assertTrue(glosarios.ART_NUM.search("el artículo 5"))
        self.assertFalse(glosarios.LEY_NUM.search("la ley penal"))

    def test_hay_tres_documentos_generados(self):
        for nombre in ("GLOSARIO_SIMPLE", "GLOSARIO_JURIDICO", "VOCABULARIO_FORENSE", "GLOSARIO"):
            self.assertTrue((RAIZ / "docs" / f"{nombre}.md").exists(), nombre)


if __name__ == "__main__":
    unittest.main()
