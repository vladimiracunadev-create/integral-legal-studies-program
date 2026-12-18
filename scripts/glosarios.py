"""Glosarios del programa: lee data/glosario/*.json y genera tres documentos.

- docs/GLOSARIO_SIMPLE.md     términos explicados en lenguaje cotidiano
- docs/GLOSARIO_JURIDICO.md   definiciones técnicas para quien ya conoce el Derecho
- docs/VOCABULARIO_FORENSE.md expresiones, latinismos, fórmulas y siglas de uso habitual

data/glosario/<area>.json  -> lista de {"termino","simple","tecnica","confundir"?,"modulos":[n]}
data/glosario/vocabulario.json -> lista de {"expresion","tipo","significado","uso"}
"""
import json
import re
import unicodedata
from pathlib import Path

import comun as c

R = c.RAIZ
CARPETA = R / "data" / "glosario"
TIPOS = ["latinismo", "fórmula de escrito", "expresión de audiencia", "resolución o trámite", "actor del proceso", "tipo de audiencia", "jerga", "sigla", "abreviatura"]
LEY_NUM = re.compile(r"\b(ley|decreto|d\.?f\.?l\.?|d\.?l\.?)\s*(n[°º.o]*\s*)?\d", re.I)
ART_NUM = re.compile(r"\bart(?:[íi]culo|\.)\s*\d", re.I)


def clave(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower().strip("¿¡«»\"' "))
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn" or ch == "\u0303")
    return re.sub(r"[^a-z0-9ñ ]", "", unicodedata.normalize("NFC", s))


def letra(s: str) -> str:
    k = clave(s)
    return (k[:1] or "#").upper() if k[:1].isalpha() else "#"


def cargar():
    terminos, vocab = [], []
    for p in sorted(CARPETA.glob("*.json")):
        datos = json.loads(p.read_text(encoding="utf-8"))
        if p.stem.startswith("vocabulario"):
            vocab.extend(datos)
        else:
            terminos.extend(dict(d, _area=p.stem) for d in datos)
    return terminos, vocab


def validar(err=None, archivos=None):
    err = [] if err is None else err
    mods = set(c.leer_temario()[1])
    vistos = {}
    for p in sorted(CARPETA.glob("*.json")):
        if archivos and p.stem not in archivos:
            continue
        try:
            datos = json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            err.append(f"glosario {p.name}: JSON inválido ({e})")
            continue
        voc = p.stem.startswith("vocabulario")
        req = ["expresion", "tipo", "significado", "uso"] if voc else ["termino", "simple", "tecnica", "modulos"]
        for d in datos:
            nombre = d.get("expresion" if voc else "termino", "?")
            for k in req:
                if not d.get(k):
                    err.append(f"glosario {p.name}: «{nombre}» sin {k}")
            texto = " ".join(str(v) for v in d.values())
            if LEY_NUM.search(texto) or ART_NUM.search(texto):
                err.append(f"glosario {p.name}: «{nombre}» cita número de ley o artículo")
            if "salario" in texto.lower() and "mínimo" in texto.lower():
                err.append(f"glosario {p.name}: «{nombre}» cita cifras de remuneración")
            if voc:
                if d.get("tipo") not in TIPOS:
                    err.append(f"glosario {p.name}: «{nombre}» tipo inválido «{d.get('tipo')}»")
            else:
                malos = [m for m in d.get("modulos", []) if m not in mods]
                if malos:
                    err.append(f"glosario {p.name}: «{nombre}» módulos inexistentes {malos}")
                if len(d.get("tecnica", "").split()) < 10:
                    err.append(f"glosario {p.name}: «{nombre}» definición técnica demasiado corta")
                if len(d.get("simple", "").split()) > 45:
                    err.append(f"glosario {p.name}: «{nombre}» definición simple demasiado larga")
            k = (voc, clave(nombre))
            if k in vistos:
                err.append(f"glosario: «{nombre}» repetido en {vistos[k]} y {p.name}")
            vistos[k] = p.name
    return err


def _por_letra(items, campo):
    items = sorted(items, key=lambda d: clave(d[campo]))
    out, actual = [], None
    for d in items:
        l = letra(d[campo])
        if l != actual:
            out += ["", f"## {l}", ""]
            actual = l
        out.append(d)
    return out


def _mods(ms):
    return ", ".join(f"[{m:02d}](../curriculum/modulos/modulo-{m:02d}.md)" for m in sorted(ms))


AVISO = ("> ⚠️ **Material de estudio, no es fuente.** Las definiciones orientan la lectura; para citar, verifica en la norma, "
         "la sentencia o la doctrina oficial vigente. Aún no las ha revisado una persona experta del área.")


def _cabecera_indice(nombres):
    letras = sorted({letra(n) for n in nombres})
    return " · ".join(f"[{l}](#{l.lower()})" for l in letras)


def simple_md(terminos):
    items = _por_letra(terminos, "termino")
    nombres = [d["termino"] for d in terminos]
    out = ["# 📘 Glosario simple", "",
           f"**{c.NUM(len(terminos))} términos** explicados sin tecnicismos, para quien empieza o necesita entender una palabra del Derecho sin leer un tratado. "
           "Cada término remite a los módulos donde se estudia. Para la definición técnica, ver el [glosario jurídico](GLOSARIO_JURIDICO.md); "
           "para las expresiones del foro, el [vocabulario forense](VOCABULARIO_FORENSE.md).", "", AVISO, "",
           _cabecera_indice(nombres)]
    for d in items:
        if isinstance(d, str):
            out.append(d)
        else:
            out.append(f"- **{d['termino']}:** {d['simple']} · *Módulos:* {_mods(d['modulos'])}")
    return "\n".join(out) + "\n"


def juridico_md(terminos):
    items = _por_letra(terminos, "termino")
    nombres = [d["termino"] for d in terminos]
    out = ["# 📕 Glosario jurídico", "",
           f"**{c.NUM(len(terminos))} términos** con definición técnica, advertencia de confusiones frecuentes y los módulos donde se estudian. "
           "Pensado para quien ya conoce los fundamentos. Jurisdicción: Chile, salvo que se indique otra. "
           "Si algo no tiene fuente oficial verificada se marca `PENDIENTE DE VERIFICAR`.", "", AVISO, "",
           _cabecera_indice(nombres)]
    for d in items:
        if isinstance(d, str):
            out.append(d)
            continue
        out += [f"### {d['termino']}", "", d["tecnica"], ""]
        if d.get("confundir"):
            out += [f"- **No confundir con:** {d['confundir']}"]
        out += [f"- **Se estudia en:** {_mods(d['modulos'])}", ""]
    return "\n".join(out) + "\n"


def vocabulario_md(vocab):
    out = ["# 🗣️ Vocabulario forense", "",
           f"**{c.NUM(len(vocab))} expresiones** que los abogados usan a diario: latinismos, fórmulas de los escritos, expresiones de audiencia, jerga del oficio, siglas y abreviaturas. "
           "Los ejemplos son **FICTICIOS**. Conviene reconocerlas al leer un expediente o escuchar una audiencia; escribirlas bien es otra tarea (módulo "
           "[73](../curriculum/modulos/modulo-73.md)).", "", AVISO, "",
           "| Tipo | Cuántas |", "|---|:-:|"]
    for t in TIPOS:
        n = sum(1 for d in vocab if d["tipo"] == t)
        if n:
            out.append(f"| {t} | {n} |")
    for t in TIPOS:
        sub = sorted([d for d in vocab if d["tipo"] == t], key=lambda d: clave(d["expresion"]))
        if not sub:
            continue
        out += ["", f"## {t.capitalize()}", "", "| Expresión | Qué significa | Cómo se usa |", "|---|---|---|"]
        for d in sub:
            f = lambda s: s.replace("|", "\\|").replace("\n", " ")
            out.append(f"| **{f(d['expresion'])}** | {f(d['significado'])} | {f(d['uso'])} |")
    return "\n".join(out) + "\n"


def indice_md(terminos, vocab):
    areas = {}
    for d in terminos:
        areas[d["_area"]] = areas.get(d["_area"], 0) + 1
    out = ["# 📖 Glosarios", "",
           "Tres documentos para tres necesidades. **Elige según lo que buscas:**", "",
           "| Documento | Para quién | Qué contiene | Entradas |", "|---|---|---|:-:|",
           f"| 📘 [Glosario simple](GLOSARIO_SIMPLE.md) | Quien empieza o es ajeno al Derecho | Definiciones en lenguaje cotidiano | {c.NUM(len(terminos))} |",
           f"| 📕 [Glosario jurídico](GLOSARIO_JURIDICO.md) | Estudiantes avanzados y profesionales | Definición técnica, confusiones frecuentes y módulos | {c.NUM(len(terminos))} |",
           f"| 🗣️ [Vocabulario forense](VOCABULARIO_FORENSE.md) | Quien lee expedientes o asiste a audiencias | Latinismos, fórmulas, expresiones de audiencia, jerga y siglas | {c.NUM(len(vocab))} |",
           "", AVISO, "",
           "## Cómo se mantienen", "",
           "Los términos viven en [`data/glosario/`](../data/glosario/) (un archivo por familia de materias) y estos documentos se **generan** con `python run.py construir`; no se editan a mano. "
           "El validador rechaza términos repetidos, definiciones sin completar, módulos inexistentes y cualquier número de ley o de artículo.", "",
           "Para añadir un término: agrégalo en el archivo de su materia con definición simple (hasta 45 palabras), definición técnica y módulos, y ejecuta `python run.py validar`. "
           "Ver [cómo contribuir](../CONTRIBUTING.md)."]
    return "\n".join(out) + "\n"
