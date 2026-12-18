import json
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))
import comun as c  # noqa: E402


class TestDatos(unittest.TestCase):
    def test_manifest_coincide_con_plan(self):
        m = json.loads((RAIZ / "manifest.json").read_text(encoding="utf-8"))
        filas = c.leer_plan()
        self.assertEqual(m["clases"], len(filas))
        self.assertEqual(m["modulos"], len(c.modulos(filas)))
        self.assertEqual(m["version"], c.VERSION)

    def test_roles_completos(self):
        roles = json.loads((RAIZ / "data" / "roles.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(roles), 21)
        for r in roles:
            for campo in ("competencias", "limites", "documentos", "fuentes"):
                self.assertTrue(r[campo], f"{r['rol']} sin {campo}")

    def test_rutas_validas(self):
        rutas = c.leer_rutas()
        self.assertEqual(len({r["id"] for r in rutas}), len(rutas))
        guias = {q.stem for q in (RAIZ / "rutas").glob("*.md")} - {"README"}
        self.assertEqual(guias, {r["id"] for r in rutas})
        for r in rutas:
            self.assertTrue(all(1 <= m <= len(c.modulos(c.leer_plan())) for m in r["modulos"]), r["id"])

    def test_licencias_presentes(self):
        for f in ("LICENSE", "LICENSE-CONTENT.md", "DATA_LICENSES.md", "THIRD_PARTY_NOTICES.md"):
            self.assertTrue((RAIZ / f).is_file(), f)


if __name__ == "__main__":
    unittest.main()
