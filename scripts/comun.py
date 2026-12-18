"""Utilidades compartidas: lectura del plan y constantes del programa.

Solo biblioteca estándar. El CSV de curriculum/ es la fuente de verdad.
"""
import csv
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
NOMBRE = "Integral Legal Studies Program"
REPO = "vladimiracunadev-create/integral-legal-studies-program"
SITIO = "https://vladimiracunadev-create.github.io/integral-legal-studies-program/"
VERSION = "0.2.0"

BLOQUES = [
    ("A", "Fundamentos y competencias", range(1, 9), "#1d4ed8"),
    ("B", "Constitucional y civil", range(9, 16), "#7c3aed"),
    ("C", "Penal e investigación", range(16, 27), "#b91c1c"),
    ("D", "Laboral, empresa y regulación", range(27, 35), "#0f766e"),
    ("E", "Público y sectores", range(35, 45), "#b45309"),
    ("F", "Internacional y comparado", range(45, 51), "#0369a1"),
    ("G", "Práctica profesional", range(51, 61), "#475569"),
]
ESTADOS = ("planificada", "borrador", "verificada", "vigente")


def bloque_de(modulo: int):
    for letra, nombre, rango, color in BLOQUES:
        if modulo in rango:
            return letra, nombre, color
    raise ValueError(modulo)


def leer_plan():
    with open(RAIZ / "curriculum" / "plan_1200_clases.csv", encoding="utf-8-sig", newline="") as f:
        filas = list(csv.DictReader(f))
    for f in filas:
        f["clase"] = int(f["clase"])
        f["modulo"] = int(f["modulo"])
        f["etapa"] = f["titulo"].split(" — ", 1)[-1]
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
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def estado_de(clase: int, estados=None):
    estados = leer_estados() if estados is None else estados
    return estados.get(str(clase), "planificada")


def escapar(t: str) -> str:
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
