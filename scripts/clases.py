"""Clases redactadas: figuras SVG, navegación, verificación.

curriculum/clases/MM/MM-NN.md      texto de la clase (escrito a mano; aquí solo se le pone la navegación)
data/clases/MM-NN.json             especificación de sus figuras; de ahí salen assets/clases/MM-NN/figN.svg
"""
import json
import re
import textwrap

import comun as c

R = c.RAIZ
CARPETA = R / "curriculum" / "clases"
MIN_PALABRAS = 5000
MIN_FIGURAS = 3
SECCIONES = ["Pregunta guía", "Resultados de aprendizaje", "Prerrequisitos", "Glosario", "Contexto", "Desarrollo conceptual",
             "Norma", "Verificación de fuente", "Jurisprudencia", "Doctrina y posiciones opuestas", "Actores y competencias",
             "Flujo", "Prueba", "Ejemplo", "Contraejemplo", "Caso incremental", "Lectura obligatoria", "Laboratorio",
             "Errores frecuentes", "Ética y sesgos", "IA y límites", "Recuperación activa", "Evaluación", "Solución y rúbrica",
             "Bibliografía y fuentes", "Fecha y disparadores de actualización"]
FUENTE = "font-family='Segoe UI, Helvetica, Arial, sans-serif'"
TIPOS_FIGURA = ("flujo", "comparacion", "jerarquia", "mapa", "linea")


def ruta_clase(codigo):
    return CARPETA / codigo.split("-")[0] / f"{codigo}.md"


def escritas(filas=None):
    filas = filas or c.leer_plan()
    return [f for f in filas if ruta_clase(f["clase"]).is_file()]


# ── figuras ──
def _e(t):
    return c.escapar(str(t))


def _lineas(t, ancho, px):
    return textwrap.wrap(str(t), max(8, int(ancho / (px * 0.54))), break_long_words=True) or [""]


def _texto(x, y, lineas, px, color="#0f172a", peso="400", ancla="start"):
    return "".join(f"<text x='{x:.0f}' y='{y + i * px * 1.35:.0f}' font-size='{px}' font-weight='{peso}' fill='{color}' text-anchor='{ancla}'>{_e(l)}</text>"
                   for i, l in enumerate(lineas))


def _caja(x, y, w, titulo, detalle, color, fondo="#fff"):
    """Devuelve (svg, alto) de una tarjeta con título y detalle ajustados al ancho."""
    lt = _lineas(titulo, w - 32, 16)
    ld = _lineas(detalle, w - 32, 13) if detalle else []
    alto = 22 + len(lt) * 22 + (len(ld) * 18 + 6 if ld else 0) + 8
    s = f"<rect x='{x:.0f}' y='{y:.0f}' width='{w:.0f}' height='{alto:.0f}' rx='12' fill='{fondo}' stroke='{color}' stroke-width='1.8'/>"
    s += _texto(x + 16, y + 30, lt, 16, "#0f172a", "700")
    if ld:
        s += _texto(x + 16, y + 30 + len(lt) * 22 + 2, ld, 13, "#334155")
    return s, alto


def figura(spec, color):
    tipo, titulo = spec["tipo"], spec["titulo"]
    lt = _lineas(titulo, 900, 21)
    y = 40 + len(lt) * 28 + 10
    cuerpo = _texto(30, 44, lt, 21, color, "700")
    if tipo == "flujo":
        for i, p in enumerate(spec["pasos"]):
            s, h = _caja(120, y, 810, p["t"], p.get("d", ""), color)
            cuerpo += s + f"<circle cx='70' cy='{y + h / 2:.0f}' r='22' fill='{color}'/>" + _texto(70, y + h / 2 + 6, [i + 1], 17, "#fff", "700", "middle")
            y += h
            if i < len(spec["pasos"]) - 1:
                cuerpo += f"<path d='M70 {y - h / 2 + 24:.0f} V{y + 16 + 8:.0f}' stroke='{color}' stroke-width='2.5' fill='none'/>"
                y += 22
    elif tipo == "comparacion":
        cols = spec["columnas"]
        w = (900 - 20 * (len(cols) - 1)) / len(cols)
        fin = y
        for i, col in enumerate(cols):
            x, yy = 30 + i * (w + 20), y
            cab = _lineas(col["t"], w - 24, 16)
            hc = 18 + len(cab) * 22
            cuerpo += f"<rect x='{x:.0f}' y='{yy}' width='{w:.0f}' height='{hc}' rx='10' fill='{color}'/>" + _texto(x + w / 2, yy + 28, cab, 16, "#fff", "700", "middle")
            yy += hc + 10
            for it in col["items"]:
                ls = _lineas(it, w - 24, 13)
                h = 16 + len(ls) * 18
                cuerpo += f"<rect x='{x:.0f}' y='{yy:.0f}' width='{w:.0f}' height='{h}' rx='8' fill='#fff' stroke='#cbd5e1'/>" + _texto(x + 12, yy + 22, ls, 13)
                yy += h + 8
            fin = max(fin, yy)
        y = fin
    elif tipo == "jerarquia":
        n = len(spec["niveles"])
        for i, p in enumerate(spec["niveles"]):
            w = 460 + (440 * i / max(1, n - 1))
            s, h = _caja(480 - w / 2, y, w, p["t"], p.get("d", ""), color, "#fff" if i else "#f1f5f9")
            cuerpo += s
            y += h + 10
    elif tipo == "mapa":
        s, h = _caja(280, y, 400, spec["centro"], spec.get("detalle", ""), color, "#f1f5f9")
        cuerpo += s
        base = y + h
        y = base + 46
        ramas = spec["ramas"]
        for i in range(0, len(ramas), 2):
            alto = 0
            for j, p in enumerate(ramas[i:i + 2]):
                x = 30 + j * 470
                s, hh = _caja(x + (24 if j == 0 else 0), y, 406, p["t"], p.get("d", ""), color)
                cuerpo += s + f"<path d='M480 {y + 26} H{(x + 430) if j == 0 else x}' stroke='{color}' stroke-width='2' fill='none'/>"
                alto = max(alto, hh)
            y += alto + 14
        cuerpo = f"<path d='M480 {base} V{y - 40}' stroke='{color}' stroke-width='2.5' fill='none'/>" + cuerpo
    elif tipo == "linea":
        inicio = y
        for p in spec["hitos"]:
            s, h = _caja(110, y, 820, p["t"], p.get("d", ""), color)
            cuerpo += s + f"<circle cx='60' cy='{y + 28}' r='10' fill='#fff' stroke='{color}' stroke-width='4'/><path d='M70 {y + 28} H110' stroke='{color}' stroke-width='2'/>"
            y += h + 14
        cuerpo = f"<path d='M60 {inicio + 28} V{y - 40}' stroke='{color}' stroke-width='3' fill='none'/>" + cuerpo
    else:
        raise ValueError(f"tipo de figura desconocido: {tipo}")
    alto = int(y + 24)
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 960 {alto}' width='960' height='{alto}' {FUENTE} role='img'>"
            f"<title>{_e(titulo)}</title><desc>{_e(spec['alt'])}</desc>"
            f"<rect width='960' height='{alto}' rx='16' fill='#f8fafc'/>{cuerpo}</svg>\n")


def specs(codigo):
    p = R / "data" / "clases" / f"{codigo}.json"
    return json.loads(p.read_text(encoding="utf-8"))["figuras"] if p.is_file() else []


def figuras(filas):
    mods = c.leer_temario()[1]
    out = {}
    for f in escritas(filas):
        color = c.COLORES[mods[f["modulo"]]["bloque"]]
        for i, s in enumerate(specs(f["clase"]), 1):
            out[R / "assets" / "clases" / f["clase"] / f"fig{i}.svg"] = figura(s, color)
    return out


# ── navegación ──
def _enlace(desde_mod, f, prefijo):
    ruta = f"{f['clase']}.md" if f["modulo"] == desde_mod else f"../{f['modulo']:02d}/{f['clase']}.md"
    if ruta_clase(f["clase"]).is_file():
        return f"[{prefijo[0]}{f['clase']}{prefijo[1]}]({ruta})"
    return f"[{prefijo[0]}{f['clase']}{prefijo[1]}](../../modulos/modulo-{f['modulo']:02d}.md#clase-{f['clase']})"


def navegacion(i, filas):
    f = filas[i]
    n, L = f["modulo"], c.leer_temario()[1][f["modulo"]]["bloque"]
    ant = _enlace(n, filas[i - 1], ("← ", "")) if i else "⛔ primera clase"
    sig = _enlace(n, filas[i + 1], ("", " →")) if i < len(filas) - 1 else "última clase ⛔"
    return (f"<!-- nav:inicio -->\n**{ant} · [⬆ Módulo {n:02d}](../../modulos/modulo-{n:02d}.md#clase-{f['clase']}) · "
            f"[📘 Bloque {L}](../../bloques/{L}/README.md) · [🏠 README principal](../../../README.md) · {sig}**\n<!-- nav:fin -->")


def aplicar_navegacion(filas):
    patron = re.compile(r"<!-- nav:inicio -->.*?<!-- nav:fin -->", re.S)
    for i, f in enumerate(filas):
        p = ruta_clase(f["clase"])
        if not p.is_file():
            continue
        t = p.read_text(encoding="utf-8")
        nav = navegacion(i, filas)
        if patron.search(t):
            nuevo = patron.sub(lambda _: nav, t)
        else:
            m = re.search(r"^# .+$", t, re.M)
            corte = m.end() if m else 0
            nuevo = t[:corte] + "\n\n" + nav + "\n" + t[corte:].rstrip() + "\n\n---\n\n" + nav + "\n"
        if nuevo != t:
            p.write_text(nuevo, encoding="utf-8", newline="\n")


# ── verificación ──
def cuerpo(t):
    for marca in ("cabecera", "pie", "nav"):
        t = re.sub(rf"<!-- {marca}:inicio -->.*?<!-- {marca}:fin -->", "", t, flags=re.S)
    return t


def palabras(t):
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)|\]\([^)]*\)|```.*?```", " ", cuerpo(t), flags=re.S)
    return len(re.findall(r"[0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+", t))


def revisar(f, err):
    cod = f["clase"]
    p = ruta_clase(cod)
    t = p.read_text(encoding="utf-8")
    pre = f"clase {cod}"
    if f"Clase {cod} · {f['titulo']}" not in t:
        err.append(f"{pre}: el título no es «# Clase {cod} · {f['titulo']}»")
    n = palabras(t)
    if n < MIN_PALABRAS:
        err.append(f"{pre}: {n} palabras (mínimo {MIN_PALABRAS})")
    titulos = re.findall(r"^## (?:\d+\. )?(.+)$", t, re.M)
    pos = -1
    for s in SECCIONES:
        idx = next((k for k, x in enumerate(titulos) if k > pos and x.startswith(s)), None)
        if idx is None:
            err.append(f"{pre}: falta la sección «{s}» o está fuera de orden")
        else:
            pos = idx
    if "FICTICIO" not in t:
        err.append(f"{pre}: no rotula ningún caso como FICTICIO")
    sp = specs(cod)
    if len(sp) < MIN_FIGURAS:
        err.append(f"{pre}: {len(sp)} figuras en data/clases/{cod}.json (mínimo {MIN_FIGURAS})")
    for i, s in enumerate(sp, 1):
        if s.get("tipo") not in TIPOS_FIGURA or not s.get("alt") or not s.get("titulo"):
            err.append(f"{pre}: figura {i} mal especificada (tipo, titulo, alt)")
            continue
        try:
            figura(s, "#000000")
        except (KeyError, TypeError, ValueError) as e:
            err.append(f"{pre}: figura {i} incompleta ({e})")
        if f"assets/clases/{cod}/fig{i}.svg" not in t:
            err.append(f"{pre}: la figura {i} no está insertada en el texto")
    if re.search(r"\bLEGALIS\b|lorem ipsum|\bTODO\b|\bXXXX\b", t):
        err.append(f"{pre}: contiene texto de plantilla o prohibido")


def repetidos(cods, err):
    """Ningún párrafo largo puede repetirse entre clases ni dentro de una: es relleno."""
    visto = {}
    for cod in cods:
        for par in re.split(r"\n\s*\n", cuerpo(ruta_clase(cod).read_text(encoding="utf-8"))):
            k = re.sub(r"\W+", " ", par.lower()).strip()
            if len(k) < 220 or par.lstrip().startswith(("|", ">", "!")):
                continue
            if k in visto:
                err.append(f"clase {cod}: párrafo repetido (ya está en {visto[k]}): «{par.strip()[:60]}…»")
            else:
                visto[k] = cod


def validar(err, codigos=None):
    filas = c.leer_plan()
    hechas = escritas(filas)
    validos = {f["clase"] for f in filas}
    for p in CARPETA.rglob("*.md"):
        if p.stem not in validos or p.parent.name != p.stem.split("-")[0]:
            err.append(f"clase {p.stem}: el archivo no corresponde a ninguna clase del plan")
    for f in hechas:
        if codigos is None or f["clase"] in codigos:
            revisar(f, err)
    repetidos([f["clase"] for f in hechas], err)
