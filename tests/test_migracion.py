"""La renumeración por inserción del módulo 03 no pierde ni confunde clases."""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import comun as c  # noqa: E402
import migrar_numeracion as m  # noqa: E402


def mover(rel, texto, validas=frozenset({"03-06", "17-04", "18-20", "95-26"})):
    return m.aplicar_tramos(texto, m.tramos(rel, texto, set(validas)))


class Reglas(unittest.TestCase):
    def test_solo_sube_el_modulo(self):
        self.assertEqual([m.nueva_clase(x) for x in ("02-10", "03-01", "05-07", "17-04", "95-26")],
                         ["02-10", "04-01", "06-07", "18-04", "96-26"])

    def test_menciones_y_enlaces(self):
        self.assertEqual(mover("docs/x.md", "Ver la clase 03-06 y los módulos 01, 03 y 95."),
                         "Ver la clase 04-06 y los módulos 01, 04 y 96.")
        self.assertEqual(mover("docs/x.md", "[03](../curriculum/modulos/modulo-03.md)"),
                         "[04](../curriculum/modulos/modulo-04.md)")

    def test_no_toca_puntajes_ni_cifras_ajenas(self):
        rubrica = "| Sobresaliente | 18-20 |"
        self.assertEqual(mover("curriculum/clases/23/23-01.md", rubrica), rubrica)
        otras = "La Ley 17.336, 95 módulos, 03-06-2025 y 30 días."
        self.assertEqual(mover("docs/x.md", otras), otras)

    def test_historicos_solo_cambian_enlaces(self):
        self.assertEqual(mover("CHANGELOG.md", "módulo 03 (modulo-03.md)"), "módulo 03 (modulo-04.md)")


class Manifiesto(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.man = json.loads(m.MANIFIESTO.read_text(encoding="utf-8"))
        ruta = c.RAIZ / "data/migraciones/2026-12-29-ampliacion-4-modulos.json"
        cls.amp = json.loads(ruta.read_text(encoding="utf-8"))["clases"]

    def test_correspondencia_uno_a_uno(self):
        clases = self.man["clases"]
        self.assertEqual(len(clases), 2026)
        self.assertEqual(len({x["id_anterior"] for x in clases}), 2026)
        self.assertEqual(len({x["id_nuevo"] for x in clases}), 2026)
        for x in clases:
            self.assertEqual(x["id_nuevo"], m.nueva_clase(x["id_anterior"]))
            self.assertEqual(x["verificacion"], "conservada", x["id_anterior"])
            self.assertEqual(x["estado_anterior"], x["estado_posterior"])

    def test_la_ampliacion_es_uno_a_uno_y_parte_donde_termino_la_primera(self):
        self.assertEqual({x["id_anterior"] for x in self.amp} & {x["id_nuevo"] for x in self.man["clases"]},
                         {x["id_nuevo"] for x in self.man["clases"]})
        self.assertEqual(len({x["id_nuevo"] for x in self.amp}), len(self.amp))
        for x in self.amp:
            self.assertEqual(x["verificacion"], "conservada", x["id_anterior"])
            self.assertEqual(x["estado_anterior"], x["estado_posterior"])

    def test_cada_clase_anterior_sigue_en_el_plan_con_su_titulo(self):
        plan = {f["clase"]: f["titulo"] for f in c.leer_plan()}
        for x in self.amp:
            self.assertEqual(plan.get(x["id_nuevo"]), x["titulo"], x["id_anterior"])
            if x["ruta_nueva"]:
                self.assertTrue((c.RAIZ / x["ruta_nueva"]).is_file(), x["ruta_nueva"])
        segundo = {x["id_anterior"]: x["id_nuevo"] for x in self.amp}
        for x in self.man["clases"]:
            self.assertEqual(plan.get(segundo[x["id_nuevo"]]), x["titulo"], x["id_anterior"])

    def test_el_modulo_nuevo_no_hereda_archivos(self):
        nuevas = {x["id_nuevo"] for x in self.man["clases"]}
        self.assertFalse([k for k in nuevas if k.startswith("03-")])
        _, tem = c.leer_temario()
        self.assertIn("Derecho romano", tem[3]["titulo"])
        self.assertEqual(tem[3]["prereqs"], [1, 2])


if __name__ == "__main__":
    unittest.main()
