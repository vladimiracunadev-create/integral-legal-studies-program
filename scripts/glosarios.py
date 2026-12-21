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


# ── Entradas adicionales: portada, bloques, letras, temáticos, confusiones e inglés ──

EXTRA = R / "data" / "glosario-extra"
FUENTE_SVG = "font-family='Segoe UI, Helvetica, Arial, sans-serif'"
AREA_PRUEBA = "g15-prueba-estadistica-forense"
TEMATICOS = [("latinismos", "📜 Latinismos", ["latinismo"]),
             ("siglas", "🔤 Siglas y abreviaturas", ["sigla", "abreviatura"]),
             ("actores", "👥 Actores del proceso", ["actor del proceso"]),
             ("audiencias", "🎙️ Audiencias y expresiones de sala", ["tipo de audiencia", "expresión de audiencia"]),
             ("escritos", "✍️ Fórmulas de escritos, trámites y jerga", ["fórmula de escrito", "resolución o trámite", "jerga"])]


def cargar_extra(nombre):
    p = EXTRA / f"{nombre}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []


def _celda(s):
    return s.replace("|", "\\|").replace("\n", " ")


def _links_mods(ms, base="../../curriculum/modulos/"):
    return ", ".join(f"[{m:02d}]({base}modulo-{m:02d}.md)" for m in sorted(ms))


def _nav():
    return "[📖 Todos los glosarios](../GLOSARIO.md) · [🏠 README principal](../../README.md)"


def _slug_letra(l):
    return "otros" if l == "#" else l.lower()


def _diccionario(terminos):
    grupos = {}
    for d in sorted(terminos, key=lambda d: clave(d["termino"])):
        grupos.setdefault(letra(d["termino"]), []).append(d)
    letras = sorted(grupos)
    barra = " · ".join(f"[{l}](letra-{_slug_letra(l)}.md)" for l in letras)
    out = {}
    for i, l in enumerate(letras):
        ant = f"[← {letras[i-1]}](letra-{_slug_letra(letras[i-1])}.md)" if i else "⛔"
        sig = f"[{letras[i+1]} →](letra-{_slug_letra(letras[i+1])}.md)" if i < len(letras) - 1 else "⛔"
        o = [f"# 📖 Diccionario · letra {l}", "", f"{ant} · {_nav()} · {sig}", "", barra, "", AVISO, "",
             f"**{c.NUM(len(grupos[l]))} términos**, con la versión simple y la técnica.", ""]
        for d in grupos[l]:
            o += [f"### {d['termino']}", "", d["tecnica"], "", f"- **En simple:** {d['simple']}"]
            if d.get("confundir"):
                o.append(f"- **No confundir con:** {d['confundir']}")
            o += [f"- **Módulos:** {_links_mods(d['modulos'])}", ""]
        out[f"letra-{_slug_letra(l)}.md"] = "\n".join(o) + "\n"
    return out, barra


def _bloques(terminos):
    bl, mods = c.leer_temario()
    letras = [b["letra"] for b in bl]
    out, filas = {}, []
    for i, b in enumerate(bl):
        L = b["letra"]
        ms = {n for n, v in mods.items() if v["bloque"] == L}
        sub = sorted([d for d in terminos if ms & set(d["modulos"])], key=lambda d: clave(d["termino"]))
        ant = f"[← {letras[i-1]}](bloque-{letras[i-1]}.md)" if i else "⛔"
        sig = f"[{letras[i+1]} →](bloque-{letras[i+1]}.md)" if i < len(letras) - 1 else "⛔"
        o = [f"# 📘 Glosario del bloque {L} — {b['nombre']}", "",
             f"{ant} · [📘 Guía del bloque](../../curriculum/bloques/{L}/README.md) · {_nav()} · {sig}", "", AVISO, "",
             f"**{c.NUM(len(sub))} términos** que se estudian en los módulos de este bloque.", "",
             "| Término | En palabras simples | Módulos |", "|---|---|---|"]
        o += [f"| **{_celda(d['termino'])}** | {_celda(d['simple'])} | {_links_mods(set(d['modulos']) & ms)} |" for d in sub]
        out[f"bloque-{L}.md"] = "\n".join(o) + "\n"
        filas.append(f"| [Bloque {L} · {b['nombre']}](glosarios/bloque-{L}.md) | {c.NUM(len(sub))} |")
    return out, filas


def _tabla_terminos(titulo, intro, sub):
    o = [f"# {titulo}", "", _nav(), "", intro, "", AVISO, "",
         "| Término | En palabras simples | Definición técnica | Módulos |", "|---|---|---|---|"]
    o += [f"| **{_celda(d['termino'])}** | {_celda(d['simple'])} | {_celda(d['tecnica'])} | {_links_mods(d['modulos'])} |"
          for d in sorted(sub, key=lambda d: clave(d["termino"]))]
    return "\n".join(o) + "\n"


def _figura(partes):
    alto = 90 + ((len(partes) + 1) // 2) * 62
    cuerpo = ""
    for i, (t, n) in enumerate(partes):
        x, y = 30 + (i % 2) * 456, 70 + (i // 2) * 62
        cuerpo += (f"<rect x='{x}' y='{y}' width='444' height='50' rx='10' fill='#fff' stroke='#1d4ed8' stroke-width='1.6'/>"
                   f"<text x='{x + 18}' y='{y + 31}' font-size='15' fill='#0f172a'>{t}</text>"
                   f"<text x='{x + 426}' y='{y + 31}' text-anchor='end' font-size='15' font-weight='700' fill='#1d4ed8'>{c.NUM(n)}</text>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 960 {alto}' {FUENTE_SVG} role='img'>"
            "<title>Los glosarios del programa</title><desc>Cada glosario y su número de entradas.</desc>"
            f"<rect width='960' height='{alto}' rx='16' fill='#f8fafc'/>"
            "<text x='30' y='44' font-size='21' font-weight='700' fill='#1d4ed8'>Los glosarios del programa</text>"
            f"{cuerpo}</svg>\n")


def adicionales(terminos, vocab):
    """Devuelve {ruta: contenido} de la portada y todas las entradas adicionales a los glosarios."""
    D = R / "docs" / "glosarios"
    out = {}
    dic, barra = _diccionario(terminos)
    blq, filas_bloque = _bloques(terminos)
    out.update({D / k: v for k, v in {**dic, **blq}.items()})
    tem = []
    for archivo, titulo, tipos in TEMATICOS:
        sub = sorted([d for d in vocab if d["tipo"] in tipos], key=lambda d: clave(d["expresion"]))
        o = [f"# {titulo}", "", _nav(), "", f"**{c.NUM(len(sub))} entradas.** Los ejemplos son **FICTICIOS**.", "", AVISO, "",
             "| Expresión | Qué significa | Cómo se usa |", "|---|---|---|"]
        o += [f"| **{_celda(d['expresion'])}** | {_celda(d['significado'])} | {_celda(d['uso'])} |" for d in sub]
        out[D / f"{archivo}.md"] = "\n".join(o) + "\n"
        tem.append((titulo, f"{archivo}.md", len(sub)))
    notas = [d for d in terminos if d.get("confundir")]
    o = ["# ⚖️ Términos que se suelen confundir", "", _nav(), "",
         f"**{c.NUM(len(notas))} términos** con la advertencia de con qué no confundirlos. Los pares más habituales están en [conceptos frente a frente](pares.md).", "", AVISO, "",
         "| Término | Con qué se confunde | Módulos |", "|---|---|---|"]
    o += [f"| **{_celda(d['termino'])}** | {_celda(d['confundir'])} | {_links_mods(d['modulos'])} |" for d in sorted(notas, key=lambda d: clave(d["termino"]))]
    out[D / "se-confunden.md"] = "\n".join(o) + "\n"
    pares = cargar_extra("confusiones")
    o = ["# 🔀 Conceptos frente a frente", "", _nav(), "",
         f"**{c.NUM(len(pares))} pares** que se usan como si fueran lo mismo. Ver también [términos que se suelen confundir](se-confunden.md).", "", AVISO, "",
         "| Concepto | Frente a | La diferencia | Módulos |", "|---|---|---|---|"]
    o += [f"| **{_celda(d['a'])}** | **{_celda(d['b'])}** | {_celda(d['diferencia'])} | {_links_mods(d['modulos'])} |" for d in sorted(pares, key=lambda d: clave(d["a"]))]
    out[D / "pares.md"] = "\n".join(o) + "\n"
    ing = cargar_extra("ingles")
    o = ["# 🌐 Inglés – español jurídico", "", _nav(), "",
         f"**{c.NUM(len(ing))} equivalencias**, con advertencia de falsos amigos (⚠️). Las instituciones extranjeras no son aplicables en Chile. "
         "Ver también el [glosario bilingüe del catálogo](../GLOSARIO_BILINGUE.md).", "", AVISO, "",
         "| Inglés | Español | Nota |", "|---|---|---|"]
    o += [f"| **{_celda(d['ingles'])}**{' ⚠️' if d.get('falso_amigo') else ''} | {_celda(d['espanol'])} | {_celda(d.get('nota', ''))} |" for d in sorted(ing, key=lambda d: clave(d["ingles"]))]
    out[D / "ingles.md"] = "\n".join(o) + "\n"
    prueba = [d for d in terminos if d["_area"] == AREA_PRUEBA]
    out[D / "prueba-estadistica-forense.md"] = _tabla_terminos("🔬 Prueba, estadística y ciencias forenses",
        f"**{c.NUM(len(prueba))} términos** para leer un informe pericial, discutir una cifra o valorar una prueba.", prueba)

    partes = [("📘 Glosario simple", len(terminos)), ("📕 Glosario jurídico", len(terminos)), ("🗣️ Vocabulario forense", len(vocab)),
              ("🔀 Conceptos frente a frente", len(pares)), ("⚖️ Se suelen confundir", len(notas)), ("🔬 Prueba y ciencias forenses", len(prueba)),
              ("🌐 Inglés – español", len(ing))] + [(t, n) for t, _, n in tem]
    out[R / "assets" / "glosarios.svg"] = _figura(partes)

    p = ["# 📖 Glosarios", "", "![Los glosarios del programa](../assets/glosarios.svg)", "",
         "El Derecho usa varios lenguajes a la vez: el de sus conceptos, el del foro, el de la prueba y el inglés de la literatura. **Elige según lo que buscas:**", "",
         "| Glosario | Para quién | Qué contiene | Entradas |", "|---|---|---|:-:|",
         f"| 📘 [Glosario simple](GLOSARIO_SIMPLE.md) | Quien empieza o es ajeno al Derecho | Definiciones en lenguaje cotidiano | {c.NUM(len(terminos))} |",
         f"| 📕 [Glosario jurídico](GLOSARIO_JURIDICO.md) | Estudiantes avanzados y profesionales | Definición técnica, confusiones y módulos | {c.NUM(len(terminos))} |",
         f"| 🗣️ [Vocabulario forense](VOCABULARIO_FORENSE.md) | Quien lee expedientes o asiste a audiencias | Todas las expresiones del foro | {c.NUM(len(vocab))} |",
         f"| 🔀 [Conceptos frente a frente](glosarios/pares.md) | Quien repasa para una evaluación | Pares que se confunden y su diferencia | {c.NUM(len(pares))} |",
         f"| ⚖️ [Se suelen confundir](glosarios/se-confunden.md) | Quien duda de un término | Con qué no confundir cada uno | {c.NUM(len(notas))} |",
         f"| 🔬 [Prueba, estadística y forense](glosarios/prueba-estadistica-forense.md) | Quien lee pericias | Prueba, cifras y ciencias forenses | {c.NUM(len(prueba))} |",
         f"| 🌐 [Inglés – español](glosarios/ingles.md) | Quien lee en inglés | Equivalencias y falsos amigos | {c.NUM(len(ing))} |"]
    p += [f"| [{t}](glosarios/{a}) | Consulta rápida | Extracto del vocabulario forense | {c.NUM(n)} |" for t, a, n in tem]
    p += ["", "## 🔎 Diccionario por letra", "", barra.replace("](letra-", "](glosarios/letra-"), "",
          "## 🧱 Por bloque", "", "El mismo término puede cambiar de sentido según el área.", "",
          "| Bloque | Términos |", "|---|:-:|", *filas_bloque, "", AVISO, "",
          "## Cómo estudiar con los glosarios", "",
          "1. Tapa la definición técnica y reconstruye el concepto desde la versión simple.",
          "2. Escribe un ejemplo FICTICIO propio y un caso que quede fuera.",
          "3. Revisa los [conceptos frente a frente](glosarios/pares.md).",
          "4. Repasa a los 7 y a los 30 días.", "",
          "## Cómo se mantienen", "",
          "Se **generan** con `python run.py construir` desde [`data/glosario/`](../data/glosario/) y [`data/glosario-extra/`](../data/glosario-extra/); no se editan a mano. "
          "El validador rechaza repetidos, campos vacíos, módulos inexistentes y números de ley o de artículo. Ver [cómo contribuir](../CONTRIBUTING.md)."]
    out[R / "docs" / "GLOSARIO.md"] = "\n".join(p) + "\n"
    return out


def seccion_modulo(n, terminos):
    """Sección «Términos de este módulo» para la página del módulo n."""
    sub = sorted([d for d in terminos if n in d["modulos"]], key=lambda d: clave(d["termino"]))
    if not sub:
        return ""
    L = c.leer_temario()[1][n]["bloque"]
    filas = "\n".join(f"- **[{d['termino']}](../../docs/glosarios/letra-{_slug_letra(letra(d['termino']))}.md):** {d['simple']}" for d in sub)
    return (f"## 📖 Términos de este módulo\n\n{c.NUM(len(sub))} términos en palabras simples. La definición técnica está en el diccionario por letra; "
            f"ver también el [glosario del bloque {L}](../../docs/glosarios/bloque-{L}.md).\n\n{filas}\n\n")


def validar_extra(err):
    mods = set(c.leer_temario()[1])
    for nombre, req in (("confusiones", ["a", "b", "diferencia", "modulos"]), ("ingles", ["ingles", "espanol"])):
        datos = cargar_extra(nombre)
        if not datos:
            err.append(f"glosario-extra: falta {nombre}.json")
        vistos = set()
        for d in datos:
            etq = d.get(req[0], "?")
            for k in req:
                if not d.get(k):
                    err.append(f"glosario-extra {nombre}: «{etq}» sin {k}")
            k = (clave(d.get(req[0], "")), clave(d.get(req[1], "")))
            if k in vistos:
                err.append(f"glosario-extra {nombre}: «{etq}» repetido")
            vistos.add(k)
            if any(m not in mods for m in d.get("modulos", [])):
                err.append(f"glosario-extra {nombre}: «{etq}» módulo inexistente")
            texto = " ".join(str(v) for v in d.values())
            if LEY_NUM.search(texto) or ART_NUM.search(texto):
                err.append(f"glosario-extra {nombre}: «{etq}» cita número de ley o artículo")
