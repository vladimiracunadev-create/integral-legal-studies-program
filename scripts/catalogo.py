"""Catálogo de reuniones, audiencias y actuaciones jurídicas.

Lee data/catalogo/*.json (una lista de registros) y genera:
- docs/CATALOGO_ACTUACIONES.md   catálogo legible, por sección
- docs/MATRIZ_TRAZABILIDAD.md    cada actuación frente a su ubicación curricular
- data/catalogo/catalogo.csv     exportación abierta para herramientas externas

El catálogo registra QUÉ actuaciones existen y DÓNDE se estudian; no contiene
las clases. Los títulos de clase deben existir en el temario.
"""
import csv
import io
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import comun as c

R = c.RAIZ
CARPETA = R / "data" / "catalogo"
SECCIONES = {
    "A": "Reuniones iniciales y de investigación jurídica",
    "B": "Reuniones y conferencias previas al juicio",
    "C": "Obtención, análisis y gestión de pruebas",
    "D": "Negociación y resolución de conflictos",
    "E": "Estrategia jurídica",
    "F": "Entrenamiento y simulación judicial",
    "G": "Audiencias y actuaciones penales estadounidenses",
    "H": "Audiencias penales chilenas",
    "I": "Actuaciones y audiencias laborales chilenas",
    "J": "Actuaciones y audiencias civiles chilenas",
    "K": "Actuaciones y audiencias de familia",
    "L": "Actuaciones constitucionales, administrativas y especiales",
    "M": "Reuniones y trámites posteriores al juicio",
    "N": "Reuniones empresariales, comerciales y corporativas",
    "O": "Reuniones internas de estudios jurídicos",
    "X": "Otras actuaciones detectadas en la segunda revisión",
}
OBLIG = ["id", "es", "en", "seccion", "categoria", "jurisdiccion", "rama", "naturaleza", "etapa",
         "participantes", "definicion", "marco", "comparacion", "modulos", "clases", "fuentes", "estado"]
LEY_NUM = re.compile(r"\b(ley|decreto|d\.?f\.?l\.?|d\.?l\.?)\s*(n[°º.o]*\s*)?\d", re.I)
ART_NUM = re.compile(r"\b(art(?:[íi]culo|\.)|rule|regla|§)\s*\d", re.I)


def cargar():
    regs = []
    for p in sorted(CARPETA.glob("*.json")):
        for d in json.loads(p.read_text(encoding="utf-8")):
            d["_archivo"] = p.name
            regs.append(d)
    return regs


def _textos(d):
    for k in ("es", "en", "definicion", "marco", "comparacion", "subcategoria"):
        yield k, str(d.get(k, ""))
    for k in ("otras", "participantes", "fuentes"):
        for v in d.get(k, []) or []:
            yield k, str(v)


def validar(err=None):
    err = [] if err is None else err
    regs = cargar()
    if not regs:
        return err
    _, mods = c.leer_temario()
    plan = {(f["modulo"], f["titulo"]) for f in c.leer_plan()}
    ids = Counter(d.get("id") for d in regs)
    for i, n in ids.items():
        if n > 1:
            err.append(f"catálogo: id repetido {i}")
    for d in regs:
        i = d.get("id", "?")
        for k in OBLIG:
            if d.get(k) in (None, "", []):
                err.append(f"catálogo {i}: falta «{k}»")
        if d.get("seccion") not in SECCIONES:
            err.append(f"catálogo {i}: sección inválida")
        for m in d.get("modulos", []):
            if m not in mods:
                err.append(f"catálogo {i}: módulo {m} inexistente")
        for cl in d.get("clases", []):
            if (cl.get("modulo"), cl.get("titulo")) not in plan:
                err.append(f"catálogo {i}: la clase «{cl.get('titulo')}» no está en el módulo {cl.get('modulo')}")
        for k, t in _textos(d):
            # «otras» recoge denominaciones informales reales (p. ej. «Rule 16 conference»)
            if LEY_NUM.search(t) or (ART_NUM.search(t) and k not in ("otras", "en")):
                err.append(f"catálogo {i}: cita un número de ley o artículo en «{k}»")
    return err


def _clase_nums():
    return {(f["modulo"], f["titulo"]): f["clase"] for f in c.leer_plan()}


def _bloque(m):
    return c.bloque_de(m)[0]


def catalogo_md(regs):
    por = defaultdict(list)
    for d in regs:
        por[d["seccion"]].append(d)
    n_jur = Counter(j for d in regs for j in d["jurisdiccion"])
    o = ["# 📚 Catálogo de reuniones, audiencias y actuaciones jurídicas", "",
         f"Catálogo estructurado de **{len(regs)} actuaciones** que se estudian en el programa, de la primera consulta con el cliente al cumplimiento de una sentencia. "
         "Cada registro indica su nombre en español e inglés, la jurisdicción, la etapa, quiénes participan y **en qué clases del temario se estudia**. "
         "Los datos viven en `data/catalogo/*.json` y se exportan a `data/catalogo/catalogo.csv`.", "",
         "> ⚠️ **Es un catálogo, no una clase.** Las clases todavía no están escritas. Las normas se nombran sin número: el detalle vigente se verifica en la fuente oficial ([fuentes](FUENTES-OFICIALES.md)). Lo extranjero **no** es aplicable en Chile; cuando no hay equivalencia exacta, el registro lo dice.", "",
         "Relacionado: [Guía de gestión de reuniones](GESTION_DE_REUNIONES.md) · [Matriz de trazabilidad](MATRIZ_TRAZABILIDAD.md) · [Derecho procesal comparado](MATRIZ_COMPARADA.md) · [Vocabulario forense](VOCABULARIO_FORENSE.md)", "",
         "## Resumen", "", "| Sección | Actuaciones |", "|---|---|"]
    for s, t in SECCIONES.items():
        if por.get(s):
            o.append(f"| [{s} · {t}](#{s.lower()}--{c.escapar(t.lower()).replace(' ', '-')}) | {len(por[s])} |")
    o += ["", "Jurisdicciones registradas: " + " · ".join(f"{j} ({n})" for j, n in n_jur.most_common()), ""]
    nums = _clase_nums()
    for s, t in SECCIONES.items():
        if not por.get(s):
            continue
        o += [f"## {s} · {t}", "", "| ID | Español | Inglés | Jurisdicción | Etapa | Clases |", "|---|---|---|---|---|---|"]
        for d in por[s]:
            cl = "<br>".join(f"{nums[(x['modulo'], x['titulo'])]:04d} · {c.escapar(x['titulo'])} (m.{x['modulo']})" for x in d["clases"] if (x["modulo"], x["titulo"]) in nums)
            o.append(f"| {d['id']} | **{c.escapar(d['es'])}** | {c.escapar(d['en'])} | {' '.join(d['jurisdiccion'])} | {c.escapar(d['etapa'])} | {cl} |")
        o.append("")
    return "\n".join(o) + "\n"


def trazabilidad_md(regs):
    nums = _clase_nums()
    sin = [d["id"] for d in regs if not any((x["modulo"], x["titulo"]) in nums for x in d["clases"])]
    por_clase = defaultdict(list)
    for d in regs:
        for x in d["clases"]:
            por_clase[(x["modulo"], x["titulo"])].append(d["id"])
    o = ["# 🧾 Matriz de trazabilidad", "",
         f"Cada una de las **{len(regs)} actuaciones** del [catálogo](CATALOGO_ACTUACIONES.md) frente a su ubicación en el temario. "
         f"Actuaciones sin clase asignada: **{len(sin)}**. Clases que atienden al menos una actuación: **{len(por_clase)}**.", "",
         "Estado de cada elemento: `planificada` significa que ya tiene ubicación curricular verificable y todavía no tiene texto de clase.", "",
         "| ID | Actuación | Bloque | Módulos | Clases | Estado |", "|---|---|---|---|---|---|"]
    for d in regs:
        mods = sorted({x["modulo"] for x in d["clases"]})
        bl = sorted({_bloque(m) for m in mods})
        cl = ", ".join(f"{nums[(x['modulo'], x['titulo'])]:04d}" for x in d["clases"] if (x["modulo"], x["titulo"]) in nums)
        o.append(f"| {d['id']} | {c.escapar(d['es'])} | {'/'.join(bl)} | {', '.join(map(str, mods))} | {cl} | {d['estado']} |")
    return "\n".join(o) + "\n"


def csv_texto(regs):
    campos = ["id", "es", "en", "otras", "seccion", "categoria", "subcategoria", "jurisdiccion", "rama", "naturaleza",
              "etapa", "participantes", "marco", "modulos", "clases", "fuentes", "estado"]
    b = io.StringIO()
    w = csv.writer(b, lineterminator="\n")
    w.writerow(campos)
    for d in regs:
        fila = []
        for k in campos:
            v = d.get(k, "")
            if k == "clases":
                v = " | ".join(f"m{x['modulo']}: {x['titulo']}" for x in v)
            elif isinstance(v, list):
                v = " | ".join(map(str, v))
            fila.append(v)
        w.writerow(fila)
    return b.getvalue()


def nuevas_clases(regs):
    """Clases propuestas como nuevas y aún no incorporadas al temario: {modulo: [titulos]}."""
    plan = {(f["modulo"], f["titulo"]) for f in c.leer_plan()}
    out = defaultdict(list)
    for d in regs:
        for x in d["clases"]:
            k = (x["modulo"], x["titulo"])
            if k not in plan and x["titulo"] not in out[x["modulo"]]:
                out[x["modulo"]].append(x["titulo"])
    return out


# Requisitos del prompt de integración que no son actuaciones: dónde vive cada uno.
REQUISITOS = [
    ("R-05", "Derecho procesal comparado (15 sistemas, 15 ejes)", "docs/MATRIZ_COMPARADA.md", "módulos 33, 34, 66–72, 74, 75", "Existente y ampliado: matriz redactada; falta verificación normativa"),
    ("R-06", "Ficha de 55 campos por actuación", "docs/ESTANDAR_CLASE_PROFUNDA.md y data/catalogo/", "todos los de las clases de actuaciones", "Pendiente: el catálogo registra los campos de ubicación; la ficha completa se redacta con cada clase"),
    ("R-07", "Ciclo integral del caso (28 etapas)", "docs/CICLO_DE_VIDA_DEL_CASO.md", "módulos 74, 75, 77, 78, 82, 83", "Nueva clase creada / integrado transversalmente"),
    ("R-08", "Argumentación, comunicación y psicología jurídica", "curriculum/temario (módulos 4, 39, 73, 74, 75, 95)", "módulos 4, 39, 73, 74, 75, 95", "Existente y ampliado"),
    ("R-09", "Biblioteca documental educativa", "docs/BIBLIOTECA_DOCUMENTAL.md y templates/", "módulos 73, 78, 82", "Planificado: catálogo hecho, documentos por redactar"),
    ("R-10", "Laboratorios y simulaciones con roles y casos ficticios", "docs/CASOS_Y_SIMULACIONES.md y labs/LABORATORIOS.md", "módulos 74, 82, 83, 95", "Planificado: marco hecho, expedientes por redactar"),
    ("R-11", "Inteligencia artificial y LegalTech; agentes y skills", "docs/IA_JURIDICA.md (sección de agentes propuestos)", "módulo 80", "Propuesto: no se implementan agentes todavía"),
    ("R-12", "Diagramas y recursos visuales (SVG)", "assets/ y diagrama Mermaid del ciclo", "—", "Pendiente: los SVG de actuaciones se crean con las clases"),
    ("R-13", "Fuentes oficiales (Chile, EE. UU. e internacionales)", "docs/FUENTES-OFICIALES.md", "módulos 7, 8, 72", "Existente y ampliado; URLs y fechas PENDIENTE DE VERIFICAR"),
    ("R-14", "Análisis crítico de series y películas jurídicas", "docs/ANALISIS_AUDIOVISUAL.md", "módulos 77, 81, 95", "Nueva clase creada / documento redactado"),
    ("R-15", "Estándar pedagógico de clase", "docs/ESTANDAR_CLASE_PROFUNDA.md", "todos", "Existente y suficiente"),
    ("R-16", "Evaluaciones y certificación interna", "assessments/", "módulos 82, 83", "Existente; las evaluaciones de actuaciones se crean con las clases"),
    ("R-17", "Taxonomía procesable (JSON y CSV)", "data/catalogo/", "—", "Nueva clase creada: catálogo y exportación CSV generados"),
    ("R-18", "Matriz de trazabilidad y segunda revisión de omisiones", "esta matriz; sección X del catálogo", "—", "Existente: omisiones registradas con ID ACT-X"),
    ("R-19", "Glosario bilingüe", "docs/GLOSARIO_BILINGUE.md", "—", "Nueva clase creada: generado desde el catálogo"),
]


def requisitos_md():
    o = ["", "## Requisitos que no son actuaciones", "",
         "Elementos del prompt de integración distintos de las actuaciones y su ubicación actual.", "",
         "| ID | Requisito | Ubicación | Módulos | Estado |", "|---|---|---|---|---|"]
    for r in REQUISITOS:
        o.append("| " + " | ".join(r) + " |")
    return "\n".join(o) + "\n"


def bilingue_md(regs):
    pares = sorted({(d["es"], d["en"], d["definicion"]) for d in regs if d["en"].strip().lower() not in ("no aplica", "")},
                   key=lambda x: (c.escapar(x[0]).lower(), x[1], x[2]))
    o = ["# 🔤 Glosario bilingüe de actuaciones jurídicas (español · inglés)", "",
         f"**{len(pares)} actuaciones** con su nombre en español y en inglés, generadas desde el [catálogo](CATALOGO_ACTUACIONES.md). "
         "Una denominación en inglés **no** implica que exista una figura equivalente en Chile: revisa la comparación de cada registro.", "",
         "| Español | Inglés | Qué es |", "|---|---|---|"]
    for es, en, df in pares:
        o.append(f"| **{c.escapar(es)}** | {c.escapar(en)} | {c.escapar(df)} |")
    return "\n".join(o) + "\n"
