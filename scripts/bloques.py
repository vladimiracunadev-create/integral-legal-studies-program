"""Páginas navegables de cada bloque (A–I) a partir de data/bloques/<LETRA>.json.

El texto pedagógico (qué trata, por qué está ahí, clase por clase) lo escriben personas o agentes en el JSON; este
módulo arma la página, las figuras SVG y el índice, y valida que no falte ninguna clase.
"""
import json
import re
import textwrap
from pathlib import Path

import comun as c

R = c.RAIZ
CARPETA = R / "data" / "bloques"
MIN_CARACTERES = 5000
FUENTE = "font-family='Segoe UI, Helvetica, Arial, sans-serif'"
LEY_NUM = re.compile(r"\b(ley|decreto|dfl|d\.l\.)\s*(n[°ºo.]*\s*)?\d[\d.]*", re.I)
ART_NUM = re.compile(r"\bart(?:[íi]culo|\.)\s*\d+", re.I)
CIERRE_TEXTO = {
    "Laboratorio adversarial: errores, sesgos y trampas de IA": "Se ponen a prueba los argumentos del módulo: se buscan errores, sesgos y respuestas de IA que parecen correctas y no lo son.",
    "Evaluación aplicada": "Se aplica lo aprendido a un caso FICTICIO del módulo y se comprueba qué quedó firme y qué falta repasar.",
    "Integración y control de vigencia": "Se unen las piezas del módulo y se revisa qué normas y fuentes deben comprobarse como vigentes antes de usarlas.",
}


def cargar(letra: str):
    p = CARPETA / f"{letra}.json"
    if not p.exists():
        return None
    return json.loads(p.read_text(encoding="utf-8"))


def _escape(t: str) -> str:
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg_mapa(letra, nombre, color, mods, filas):
    """Mapa de los módulos del bloque: una tarjeta por módulo con su número y cantidad de clases."""
    n = len(mods)
    cols = 2 if n > 6 else 1 if n <= 3 else 2
    filas_n = -(-n // cols)
    ancho, alto = 960, 120 + filas_n * 92
    caja = (ancho - 80 - (cols - 1) * 20) / cols
    cuerpo = ""
    for i, (num, titulo, total) in enumerate(mods):
        x = 40 + (i % cols) * (caja + 20)
        y = 96 + (i // cols) * 92
        lineas = textwrap.wrap(titulo, int(caja / 8.4))[:2]
        t = "".join(f"<text x='{x + 74:.0f}' y='{y + 30 + k * 20}' font-size='15' fill='#0f172a'>{_escape(l)}</text>" for k, l in enumerate(lineas))
        cuerpo += (f"<rect x='{x:.0f}' y='{y}' width='{caja:.0f}' height='76' rx='12' fill='#fff' stroke='{color}' stroke-width='2'/>"
                   f"<rect x='{x:.0f}' y='{y}' width='58' height='76' rx='12' fill='{color}'/>"
                   f"<text x='{x + 29:.0f}' y='{y + 46}' text-anchor='middle' font-size='22' font-weight='700' fill='#fff'>{num:02d}</text>"
                   f"{t}<text x='{x + 74:.0f}' y='{y + 68}' font-size='12' fill='#475569'>{total} clases</text>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {ancho} {alto}' {FUENTE} role='img'>"
            f"<title>Bloque {letra} — {_escape(nombre)}</title>"
            f"<desc>Mapa de los {n} módulos del bloque {letra} con su cantidad de clases.</desc>"
            f"<rect width='{ancho}' height='{alto}' rx='18' fill='#f8fafc'/>"
            f"<text x='40' y='52' font-size='26' font-weight='700' fill='{color}'>Bloque {letra} · {_escape(nombre)}</text>"
            f"<text x='40' y='78' font-size='14' fill='#475569'>{n} módulos · {sum(m[2] for m in mods)} clases</text>"
            f"{cuerpo}</svg>\n")


def svg_barras(letra, nombre, color, mods):
    """Cantidad de clases por módulo, en barras horizontales."""
    n = len(mods)
    maximo = max(m[2] for m in mods) or 1
    alto = 90 + n * 34
    cuerpo = ""
    for i, (num, titulo, total) in enumerate(mods):
        y = 76 + i * 34
        largo = 560 * total / maximo
        cuerpo += (f"<text x='40' y='{y + 16}' font-size='13' fill='#0f172a'>{num:02d} · {_escape(textwrap.shorten(titulo, 34, placeholder='…'))}</text>"
                   f"<rect x='310' y='{y}' width='{largo:.0f}' height='22' rx='6' fill='{color}'/>"
                   f"<text x='{310 + largo + 8:.0f}' y='{y + 16}' font-size='13' fill='#475569'>{total}</text>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 960 {alto}' {FUENTE} role='img'>"
            f"<title>Clases por módulo del bloque {letra}</title>"
            f"<desc>Cantidad de clases de cada módulo del bloque {letra}; las tres últimas de cada módulo son de cierre.</desc>"
            f"<rect width='960' height='{alto}' rx='18' fill='#f8fafc'/>"
            f"<text x='40' y='46' font-size='20' font-weight='700' fill='{color}'>Clases por módulo · bloque {letra}</text>"
            f"{cuerpo}</svg>\n")


def figuras(filas):
    """Devuelve {ruta: contenido SVG} para cada bloque."""
    out = {}
    bl, mods = c.leer_temario()
    for b in bl:
        L = b["letra"]
        color = c.COLORES[L]
        datos = []
        for n in sorted(k for k, v in mods.items() if v["bloque"] == L):
            datos.append((n, mods[n]["titulo"], sum(1 for f in filas if f["modulo"] == n)))
        out[R / "assets" / "bloques" / f"{L}-mapa.svg"] = svg_mapa(L, b["nombre"], color, datos, filas)
        out[R / "assets" / "bloques" / f"{L}-clases.svg"] = svg_barras(L, b["nombre"], color, datos)
    return out


def _parrafos(t: str) -> str:
    return "\n\n".join(p.strip() for p in t.split("\n\n") if p.strip())


def pagina(b, d, filas, mods_info):
    L, nombre = b["letra"], b["nombre"]
    todos = [x["letra"] for x in c.leer_temario()[0]]
    i = todos.index(L)
    ant = f"[← {todos[i-1]}](../{todos[i-1]}/README.md)" if i else "⛔ primer bloque"
    sig = f"[{todos[i+1]} →](../{todos[i+1]}/README.md)" if i < len(todos) - 1 else "último bloque ⛔"
    mods = sorted(k for k, v in mods_info.items() if v["bloque"] == L)
    total = sum(1 for f in filas if f["modulo"] in mods)
    L_ = []
    a = L_.append
    a(f"# 📘 Bloque {L} — {nombre}\n")
    a(f"**{ant} · [📚 Todos los bloques](../README.md) · [🏠 README principal](../../../README.md) · {sig}**\n")
    a("**Saltar a un módulo:** " + " · ".join(f"[{n:02d}](../../modulos/modulo-{n:02d}.md)" for n in mods) + "\n")
    a(f"![Mapa de los módulos del bloque {L}](../../../assets/bloques/{L}-mapa.svg)\n")
    import clases as redactadas
    hechas = sum(1 for f in redactadas.escritas() if f["modulo"] in mods)
    estado = (f"**{hechas} de {total}** clases ya están redactadas (borrador con apoyo de IA, sin revisión experta); las demás están planificadas" if hechas
              else "Las clases están **planificadas**: el temario y esta guía explican qué se estudiará, pero sus textos aún no están escritos")
    a(f"> **Estado.** Este bloque reúne {len(mods)} módulos y {total} clases. {estado}. "
      "Nada aquí es asesoría jurídica ni una norma verificada; las normas se comprueban en la fuente oficial al desarrollar cada clase.\n")
    a("## De qué trata\n")
    a(_parrafos(d["de_que_trata"]) + "\n")
    a("## Por qué está en ese lugar de la ruta\n")
    a(_parrafos(d["por_que_aqui"]) + "\n")
    a("## Antes de empezar\n")
    a(_parrafos(d["antes_de_empezar"]) + "\n")
    a("## Mapa del bloque\n")
    a("| Módulo | Qué recorre | Clases |\n|:-:|---|:-:|")
    primera = {}
    for f in filas:
        primera.setdefault(f["modulo"], f["clase"])
    for n in mods:
        cl = [f for f in filas if f["modulo"] == n]
        a(f"| [{n:02d}](../../modulos/modulo-{n:02d}.md) | **{mods_info[n]['titulo']}** — {d['modulos'][f'{n:02d}']['resumen']} | {cl[0]['clase']}–{cl[-1]['clase']} ({len(cl)}) |")
    a("")
    a(f"![Clases por módulo del bloque {L}](../../../assets/bloques/{L}-clases.svg)\n")
    a("## Cómo se conectan los módulos\n")
    a(_parrafos(d["hilo"]) + "\n")
    a("## Clase por clase\n")
    a("Cada clase tiene su número de módulo y clase (MM-NN), el enlace al módulo y una explicación breve de lo que enseñará. Las tres últimas clases de cada módulo son de cierre y se repiten en todos.\n")
    for n in mods:
        e = d["modulos"][f"{n:02d}"]
        a(f"### Módulo {n:02d} — {mods_info[n]['titulo']}\n")
        a(_parrafos(e["resumen"]) + "\n")
        for f in (x for x in filas if x["modulo"] == n):
            txt = e["clases"].get(f["titulo"]) if f["tipo"] == "contenido" else CIERRE_TEXTO.get(f["titulo"], "")
            a(f"- **[{f['clase']} · {f['titulo']}](../../modulos/modulo-{n:02d}.md#clase-{f['clase']})** — {txt}")
        a("")
    a("## Conceptos clave\n")
    for k in d["conceptos_clave"]:
        a(f"### {k['titulo']}\n")
        a(_parrafos(k["texto"]) + "\n")
    a("## Errores frecuentes y malentendidos\n")
    a("| Error común | Cómo corregirlo |\n|---|---|")
    for k in d["errores_frecuentes"]:
        a(f"| {k['error']} | {k['correccion']} |")
    a("")
    a("## Al terminar podrás\n")
    for x in d["al_terminar"]:
        a(f"- {x}")
    a("")
    a("## Cómo estudiar el bloque\n")
    a(_parrafos(d["como_estudiar"]) + "\n")
    a("## Fuentes del bloque\n")
    a("Fuentes oficiales para empezar a verificar. La lista completa y cómo comprobar una norma están en [Fuentes oficiales](../../../docs/FUENTES-OFICIALES.md).\n")
    a("| Fuente | Para qué sirve |\n|---|---|")
    for k in d["fuentes"]:
        a(f"| [{k['nombre']}]({k['url']}) | {k['descripcion']} |")
    a("")
    a("> La IA nunca es fuente. Este texto es una guía de estudio hecha con apoyo de IA y **sin revisión de una persona experta**: se comprueba siempre contra la norma o el fallo oficial.\n")
    return "\n".join(L_)


def indice(filas, mods_info):
    bl = c.leer_temario()[0]
    o = ["# 📚 Los bloques del programa\n",
         "**[🏠 README principal](../../README.md) · [📋 Índice de clases](../INDEX.md) · [🧭 Rutas por rol](../../rutas/README.md)**\n",
         "Cada bloque tiene una guía navegable: de qué trata, por qué está en ese lugar de la ruta, qué enseña cada clase, conceptos clave, errores frecuentes y fuentes oficiales.\n",
         "| Bloque | Módulos | Clases | Guía |\n|:-:|---|:-:|---|"]
    for b in bl:
        L = b["letra"]
        ms = sorted(k for k, v in mods_info.items() if v["bloque"] == L)
        n = sum(1 for f in filas if f["modulo"] in ms)
        guia = f"[Abrir guía del bloque {L}]({L}/README.md)" if cargar(L) else "en preparación"
        o.append(f"| **{L}** · {b['nombre']} | {ms[0]:02d}–{ms[-1]:02d} ({len(ms)}) | {n} | {guia} |")
    o.append("")
    return "\n".join(o)


def tabla_readme(filas, mods_info):
    bl = c.leer_temario()[0]
    o = ["| Bloque | Módulos | Clases | Guía navegable |", "|:-:|---|:-:|---|"]
    for b in bl:
        L = b["letra"]
        ms = sorted(k for k, v in mods_info.items() if v["bloque"] == L)
        n = sum(1 for f in filas if f["modulo"] in ms)
        guia = f"[📘 Bloque {L}](curriculum/bloques/{L}/README.md)" if cargar(L) else "en preparación"
        o.append(f"| **{L}** · {b['nombre']} | {ms[0]:02d}–{ms[-1]:02d} | {n} | {guia} |")
    return "\n".join(o)


def paginas(filas):
    """Devuelve {ruta: texto} de las páginas y el índice; omite los bloques sin JSON."""
    bl, mods_info = c.leer_temario()
    out = {R / "curriculum" / "bloques" / "README.md": indice(filas, mods_info)}
    for b in bl:
        d = cargar(b["letra"])
        if d:
            out[R / "curriculum" / "bloques" / b["letra"] / "README.md"] = pagina(b, d, filas, mods_info)
    return out


def validar(err):
    filas = c.leer_plan()
    bl, mods_info = c.leer_temario()
    for b in bl:
        L = b["letra"]
        p = CARPETA / f"{L}.json"
        if not p.exists():
            err.append(f"bloque {L}: falta data/bloques/{L}.json")
            continue
        d = cargar(L)
        try:
            texto = pagina(b, d, filas, mods_info)
        except (KeyError, TypeError) as e:
            err.append(f"bloque {L}: JSON incompleto ({e})")
            continue
        if len(texto) < MIN_CARACTERES:
            err.append(f"bloque {L}: la página tiene {len(texto)} caracteres (mínimo {MIN_CARACTERES})")
        s = json.dumps(d, ensure_ascii=False)
        if LEY_NUM.search(s) or ART_NUM.search(s):
            err.append(f"bloque {L}: contiene número de ley, decreto o artículo")
        for n in sorted(k for k, v in mods_info.items() if v["bloque"] == L):
            e = d["modulos"].get(f"{n:02d}", {})
            for f in filas:
                if f["modulo"] == n and f["tipo"] == "contenido" and len(e.get("clases", {}).get(f["titulo"], "")) < 40:
                    err.append(f"bloque {L}: módulo {n:02d} sin descripción de «{f['titulo'][:50]}»")
        if not (R / "curriculum" / "bloques" / L / "README.md").exists():
            err.append(f"bloque {L}: falta la página generada")


def svg_recorrido(n, titulo, color, clases):
    """Recorrido de las clases de un módulo: contenido en color y cierre en gris."""
    cols = 3
    filas_n = -(-len(clases) // cols)
    alto = 90 + filas_n * 56
    ancho_caja = 290
    cuerpo = ""
    for i, k in enumerate(clases):
        x = 30 + (i % cols) * (ancho_caja + 12)
        y = 70 + (i // cols) * 56
        cierre = k["tipo"] == "cierre"
        fill = "#e2e8f0" if cierre else "#fff"
        borde = "#64748b" if cierre else color
        etq = _escape(textwrap.shorten(k["titulo"], 36, placeholder="…"))
        cuerpo += (f"<rect x='{x}' y='{y}' width='{ancho_caja}' height='46' rx='9' fill='{fill}' stroke='{borde}' stroke-width='1.6'/>"
                   f"<rect x='{x}' y='{y}' width='54' height='46' rx='9' fill='{borde}'/>"
                   f"<text x='{x + 27}' y='{y + 28}' text-anchor='middle' font-size='14' font-weight='700' fill='#fff'>{k['clase']}</text>"
                   f"<text x='{x + 62}' y='{y + 28}' font-size='12.5' fill='#0f172a'>{etq}</text>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 960 {alto}' {FUENTE} role='img'>"
            f"<title>Recorrido del módulo {n:02d}</title>"
            f"<desc>Secuencia de las {len(clases)} clases del módulo {n:02d}; las tres últimas son de cierre.</desc>"
            f"<rect width='960' height='{alto}' rx='16' fill='#f8fafc'/>"
            f"<text x='30' y='44' font-size='19' font-weight='700' fill='{color}'>Recorrido · {_escape(textwrap.shorten(titulo, 60, placeholder='…'))}</text>"
            f"{cuerpo}</svg>\n")


def figuras_modulos(filas):
    out = {}
    for n, v in c.leer_temario()[1].items():
        cl = [f for f in filas if f["modulo"] == n]
        out[R / "assets" / "modulos" / f"modulo-{n:02d}-recorrido.svg"] = svg_recorrido(n, v["titulo"], c.COLORES[v["bloque"]], cl)
    return out


def explicacion_modulo(n, clases):
    """Resumen y clase por clase del módulo n, o None si el bloque aún no está redactado."""
    letra = c.leer_temario()[1][n]["bloque"]
    d = cargar(letra)
    e = d["modulos"].get(f"{n:02d}") if d else None
    if not e:
        return None
    lineas = []
    todas = c.leer_plan()
    mods_total = max(f["modulo"] for f in todas)
    for i, k in enumerate(clases):
        txt = e["clases"].get(k["titulo"]) if k["tipo"] == "contenido" else CIERRE_TEXTO.get(k["titulo"], "")
        if i > 0:
            ant = f"[← {clases[i-1]['clase']}](#clase-{clases[i-1]['clase']})"
        elif n > 1:
            pc = [f for f in todas if f["modulo"] == n - 1][-1]["clase"]
            ant = f"[← {pc}](modulo-{n-1:02d}.md#clase-{pc})"
        else:
            ant = "⛔ primera clase"
        if i < len(clases) - 1:
            sig = f"[{clases[i+1]['clase']} →](#clase-{clases[i+1]['clase']})"
        elif n < mods_total:
            nc = [f for f in todas if f["modulo"] == n + 1][0]["clase"]
            sig = f"[{nc} →](modulo-{n+1:02d}.md#clase-{nc})"
        else:
            sig = "última clase ⛔"
        import clases as redactadas
        titulo_c = f"[{k['titulo']} 📄](../clases/{n:02d}/{k['clase']}.md)" if redactadas.ruta_clase(k["clase"]).is_file() else k["titulo"]
        lineas.append(f"<a id=\"clase-{k['clase']}\"></a>\n- **{k['clase']} · {titulo_c}** — {txt}  \n  <sub>{ant} · [⬆ Módulo {n:02d}](modulo-{n:02d}.md) · [📘 Bloque {letra}](../bloques/{letra}/README.md) · {sig}</sub>")
    return e["resumen"], "\n".join(lineas), letra


CARPETA_MOD = R / "data" / "modulos"
MIN_MODULO = 5000


def cargar_modulo(n):
    p = CARPETA_MOD / f"{n:02d}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def texto_modulo(n, clases):
    """Cuerpo pedagógico completo del módulo n (cadena vacía si el bloque aún no está redactado)."""
    ex = explicacion_modulo(n, clases)
    if not ex:
        return ""
    resumen, porclase, L = ex
    d = cargar_modulo(n)
    o = []
    a = o.append
    a("## 📖 De qué trata\n")
    a(resumen + "\n")
    if d:
        a(_parrafos(d["de_que_trata"]) + "\n")
    a(f"![Recorrido de las clases del módulo {n:02d}](../../assets/modulos/modulo-{n:02d}-recorrido.svg)\n")
    if d:
        a("## 🧭 Por qué está en ese lugar de la ruta\n")
        a(_parrafos(d["por_que_aqui"]) + "\n")
        a("## 🧰 Antes de empezar\n")
        a(_parrafos(d["antes_de_empezar"]) + "\n")
    a("## 🔎 Clase por clase\n")
    a("Qué enseña cada clase, en lenguaje simple. Las que tienen 📄 ya están redactadas (borrador, sin revisión experta); las demás están planificadas.\n")
    a(porclase + "\n")
    if d:
        a("## 💡 Conceptos clave\n")
        for k in d["conceptos_clave"]:
            a(f"### {k['titulo']}\n")
            a(_parrafos(k["texto"]) + "\n")
        a("## ⚠️ Errores frecuentes y malentendidos\n")
        a("| Error común | Cómo corregirlo |\n|---|---|")
        for k in d["errores_frecuentes"]:
            a(f"| {k['error']} | {k['correccion']} |")
        a("")
        a("## ✅ Al terminar podrás\n")
        for x in d["al_terminar"]:
            a(f"- {x}")
        a("")
        a("## 📚 Cómo estudiar el módulo\n")
        a(_parrafos(d["como_estudiar"]) + "\n")
        a("## 🏛️ Fuentes del módulo\n")
        a("Fuentes oficiales para empezar a verificar. La lista completa y cómo comprobar una norma están en [Fuentes oficiales](../../docs/FUENTES-OFICIALES.md).\n")
        a("| Fuente | Para qué sirve |\n|---|---|")
        for k in d["fuentes"]:
            a(f"| [{k['nombre']}]({k['url']}) | {k['descripcion']} |")
        a("")
    a(f"## 🔗 Dónde encaja\n\nEste módulo pertenece al [bloque {L}](../bloques/{L}/README.md), que explica el lugar del bloque en la ruta, los conceptos clave, los errores frecuentes y las fuentes oficiales.\n")
    return "\n".join(o)


def validar_modulos(err):
    filas = c.leer_plan()
    for n, v in c.leer_temario()[1].items():
        d = cargar_modulo(n)
        if not d:
            err.append(f"módulo {n:02d}: falta data/modulos/{n:02d}.json")
            continue
        cl = [f for f in filas if f["modulo"] == n]
        try:
            texto = texto_modulo(n, cl)
        except (KeyError, TypeError) as e:
            err.append(f"módulo {n:02d}: JSON incompleto ({e})")
            continue
        if len(texto) < MIN_MODULO:
            err.append(f"módulo {n:02d}: el cuerpo tiene {len(texto)} caracteres (mínimo {MIN_MODULO})")
        s = json.dumps(d, ensure_ascii=False)
        if LEY_NUM.search(s) or ART_NUM.search(s):
            err.append(f"módulo {n:02d}: contiene número de ley, decreto o artículo")
