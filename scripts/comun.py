"""Utilidades compartidas: lectura del plan y constantes del programa.

Solo biblioteca estándar. El CSV de curriculum/ es la fuente de verdad.
"""
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
NOMBRE = "Integral Legal Studies Program"
REPO = "vladimiracunadev-create/integral-legal-studies-program"
SITIO = "https://vladimiracunadev-create.github.io/integral-legal-studies-program/"
VERSION = "0.2.0"

COLORES = {"A": "#1d4ed8", "B": "#7c3aed", "C": "#0f766e", "D": "#b91c1c", "E": "#b45309",
           "F": "#0369a1", "G": "#be185d", "H": "#475569", "I": "#0d9488"}
ESTADOS = ("planificada", "borrador", "verificada", "vigente")
CIERRE = ("Laboratorio adversarial: errores, sesgos y trampas de IA",
          "Evaluación aplicada",
          "Integración y control de vigencia")
NUM = lambda n: f"{n:,}".replace(",", ".")


def leer_temario():
    """Parsea curriculum/temario/*.md. Devuelve (bloques, modulos).

    bloques: [{letra, nombre, desc, modulos:[n]}]; modulos: {n: {titulo, objetivo, prereqs, temas, bloque}}
    """
    bloques, mods = [], {}
    for p in sorted((RAIZ / "curriculum" / "temario").glob("*.md")):
        actual = None
        for linea in p.read_text(encoding="utf-8").splitlines():
            m = re.match(r"# Bloque ([A-Z]) · (.+)", linea)
            if m:
                bloques.append({"letra": m[1], "nombre": m[2].strip(), "desc": "", "modulos": []})
                continue
            if linea.startswith("> ") and bloques and not bloques[-1]["desc"] and actual is None:
                bloques[-1]["desc"] = linea[2:].strip()
                continue
            m = re.match(r"## (\d+) · (.+)", linea)
            if m:
                n = int(m[1])
                actual = {"titulo": m[2].strip(), "objetivo": "", "prereqs": [], "temas": [], "bloque": bloques[-1]["letra"]}
                mods[n] = actual
                bloques[-1]["modulos"].append(n)
                continue
            if actual is None:
                continue
            if linea.startswith("Objetivo:"):
                actual["objetivo"] = linea.split(":", 1)[1].strip()
            elif linea.startswith("Prerrequisitos:"):
                actual["prereqs"] = [int(x) for x in re.findall(r"\d+", linea)]
            elif linea.startswith("- "):
                actual["temas"].append(linea[2:].strip())
    bloques.sort(key=lambda b: b["letra"])
    return bloques, dict(sorted(mods.items()))


def bloques():
    return [(b["letra"], b["nombre"], b["modulos"], COLORES[b["letra"]]) for b in leer_temario()[0]]


def bloque_de(modulo: int):
    _, mods = leer_temario()
    if modulo not in mods:
        raise ValueError(modulo)
    letra = mods[modulo]["bloque"]
    nombre = next(b["nombre"] for b in leer_temario()[0] if b["letra"] == letra)
    return letra, nombre, COLORES[letra]


def leer_plan():
    """Una fila por clase: los temas de cada módulo y tres clases de cierre."""
    _, mods = leer_temario()
    filas = []
    for n, m in mods.items():
        for i, tema in enumerate(list(m["temas"]) + list(CIERRE)):
            filas.append({"clase": f"{n:02d}-{i + 1:02d}", "modulo": n, "bloque": m["bloque"], "area": m["titulo"],
                          "titulo": tema, "etapa": tema, "tipo": "cierre" if i >= len(m["temas"]) else "contenido"})
    return filas


def modulos(filas):
    """Devuelve [(numero, area, [filas])] en orden."""
    out = {}
    for f in filas:
        out.setdefault(f["modulo"], {"area": f["area"], "clases": []})["clases"].append(f)
    return [(n, d["area"], d["clases"]) for n, d in sorted(out.items())]


def leer_rutas():
    return json.loads((RAIZ / "data" / "rutas.json").read_text(encoding="utf-8"))


def leer_estados():
    p = RAIZ / "curriculum" / "estado.json"
    estados = {f.stem: "borrador" for f in (RAIZ / "curriculum" / "clases").rglob("*.md")}
    if p.exists():
        estados.update(json.loads(p.read_text(encoding="utf-8")))
    return estados


def estado_de(clase: str, estados=None):
    estados = leer_estados() if estados is None else estados
    return estados.get(clase, "planificada")


def escapar(t: str) -> str:
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
