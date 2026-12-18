"""Genera los gráficos SVG originales del programa a partir del plan.

Uso: python scripts/generar_figuras.py
"""
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as c  # noqa: E402

FUENTE = "font-family='Segoe UI, Helvetica, Arial, sans-serif'"


def portada(filas, mods):
    bl = c.bloques()
    stats = [(str(len(mods)), "módulos"), (c.NUM(len(filas)), "clases"), (str(len(c.leer_rutas())), "rutas"), ("21", "laboratorios")]
    caj = ""
    for i, (v, l) in enumerate(stats):
        x = 40 + i * 222
        caj += (f"<rect x='{x}' y='170' width='208' height='96' rx='12' fill='#fff' fill-opacity='.08' stroke='#93c5fd' stroke-opacity='.4'/>"
                f"<text x='{x + 104}' y='218' text-anchor='middle' font-size='42' font-weight='700' fill='#fff'>{v}</text>"
                f"<text x='{x + 104}' y='247' text-anchor='middle' font-size='17' fill='#cbd5e1'>{l}</text>")
    franjas = ""
    ancho = 880 / len(bl)
    for i, (letra, nombre, rango, color) in enumerate(bl):
        x = 40 + i * ancho
        franjas += (f"<rect x='{x + 2:.0f}' y='296' width='{ancho - 4:.0f}' height='84' rx='10' fill='{color}'/>"
                    f"<text x='{x + ancho / 2:.0f}' y='328' text-anchor='middle' font-size='20' font-weight='700' fill='#fff'>{letra}</text>"
                    f"<text x='{x + ancho / 2:.0f}' y='352' text-anchor='middle' font-size='12' fill='#fff'>{min(rango):02d}–{max(rango):02d}</text>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 960 420' {FUENTE} role='img'>"
            f"<title>{c.NOMBRE}</title>"
            "<desc>Portada: módulos, clases, rutas y laboratorios de Derecho, justicia y práctica jurídica con Chile como jurisdicción principal.</desc>"
            "<defs><linearGradient id='f' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#0f172a'/><stop offset='1' stop-color='#1e3a8a'/></linearGradient></defs>"
            "<rect width='960' height='420' rx='18' fill='url(#f)'/>"
            "<text x='480' y='66' text-anchor='middle' font-size='36' font-weight='700' fill='#fff'>Integral Legal Studies Program</text>"
            "<text x='480' y='108' text-anchor='middle' font-size='24' fill='#93c5fd'>Derecho, justicia y práctica jurídica</text>"
            "<text x='480' y='144' text-anchor='middle' font-size='17' fill='#cbd5e1'>Fuente oficial · vigencia verificada · jurisdicción explícita · la IA nunca es fuente</text>"
            f"{caj}{franjas}</svg>\n")


def mapa(mods):
    filas_n = -(-len(mods) // 10)
    alto = 70 + filas_n * 76 + 56
    celdas = ""
    for n, area, _ in mods:
        col, fila = (n - 1) % 10, (n - 1) // 10
        letra, nombre, color = c.bloque_de(n)
        x, y = 20 + col * 94, 70 + fila * 76
        lin = textwrap.wrap(area, 18, break_long_words=True)
        if len(lin) > 2:
            lin = lin[:2]
            lin[1] = textwrap.shorten(lin[1] + " …", 18, placeholder="…")
        corto = "".join(f"<tspan x='{x + 44}' dy='{0 if i == 0 else 10}'>{c.escapar(l)}</tspan>" for i, l in enumerate(lin))
        celdas += (f"<g><title>{c.escapar(f'{n:02d} · {area}')}</title>"
                   f"<rect x='{x}' y='{y}' width='88' height='68' rx='8' fill='{color}'/>"
                   f"<text x='{x + 44}' y='{y + 30}' text-anchor='middle' font-size='22' font-weight='700' fill='#fff'>{n:02d}</text>"
                   f"<text x='{x + 44}' y='{y + 48}' text-anchor='middle' font-size='8.5' fill='#fff'>{corto}</text></g>")
    leyenda = ""
    ly = 70 + filas_n * 76 + 14
    for i, (letra, nombre, rango, color) in enumerate(c.bloques()):
        x = 20 + i * 118
        leyenda += (f"<rect x='{x}' y='{ly}' width='14' height='14' rx='3' fill='{color}'/>"
                    f"<text x='{x + 20}' y='{ly + 12}' font-size='11' fill='#334155'>{letra} · {c.escapar(textwrap.shorten(nombre, 14, placeholder='…'))}</text>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 960 {alto}' {FUENTE} role='img'>"
            f"<title>Mapa de los {len(mods)} módulos</title><desc>Módulos en filas de diez, coloreados por bloque.</desc>"
            f"<rect width='960' height='{alto}' rx='14' fill='#f8fafc'/>"
            f"<text x='480' y='40' text-anchor='middle' font-size='24' font-weight='700' fill='#0f172a'>{len(mods)} módulos · {c.NUM(sum(len(m[2]) for m in mods))} clases</text>"
            f"{celdas}{leyenda}</svg>\n")


def flujo():
    pasos = [("1", "Pregunta guía"), ("2", "Lectura"), ("3", "Fuente oficial"), ("4", "Caso y laboratorio"),
             ("5", "Reconstrucción"), ("6", "Evaluación"), ("7", "Repaso 7 y 30 días")]
    x, out = 20, ""
    for i, (n, t) in enumerate(pasos):
        out += (f"<rect x='{x}' y='70' width='118' height='96' rx='12' fill='#1e3a8a'/>"
                f"<text x='{x + 59}' y='104' text-anchor='middle' font-size='24' font-weight='700' fill='#fff'>{n}</text>"
                f"<text x='{x + 59}' y='136' text-anchor='middle' font-size='12.5' fill='#fff'>{c.escapar(t)}</text>")
        if i < len(pasos) - 1:
            out += f"<path d='M{x + 122} 118 h14' stroke='#64748b' stroke-width='3' marker-end='url(#a)'/>"
        x += 136
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 980 210' {FUENTE} role='img'>"
            "<title>Ciclo de estudio de cada clase</title><desc>Siete pasos: pregunta guía, lectura, fuente oficial, caso y laboratorio, reconstrucción, evaluación y repaso.</desc>"
            "<defs><marker id='a' markerWidth='6' markerHeight='6' refX='5' refY='3' orient='auto'><path d='M0 0L6 3L0 6z' fill='#64748b'/></marker></defs>"
            "<rect width='980' height='210' rx='14' fill='#f8fafc'/>"
            "<text x='490' y='40' text-anchor='middle' font-size='22' font-weight='700' fill='#0f172a'>Ciclo de cada clase</text>"
            f"{out}<text x='490' y='192' text-anchor='middle' font-size='13' fill='#475569'>Si no sale a los 7 y 30 días, todavía no está aprendido.</text></svg>\n")


def tarjeta(n, area, clases):
    letra, nombre, color = c.bloque_de(n)
    lineas = textwrap.wrap(area, 26)[:3]
    txt = "".join(f"<text x='24' y='{112 + i * 26}' font-size='20' font-weight='600' fill='#fff'>{c.escapar(l)}</text>" for i, l in enumerate(lineas))
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 480 220' {FUENTE} role='img'>"
            f"<title>Módulo {n:02d}: {c.escapar(area)}</title>"
            f"<desc>Módulo {n} del bloque {letra} ({c.escapar(nombre)}), con {len(clases)} clases.</desc>"
            f"<rect width='480' height='220' rx='16' fill='{color}'/>"
            f"<text x='24' y='56' font-size='40' font-weight='700' fill='#fff'>{n:02d}</text>"
            f"<text x='456' y='50' text-anchor='end' font-size='14' fill='#fff' fill-opacity='.85'>Bloque {letra} · {c.escapar(nombre)}</text>"
            f"{txt}"
            f"<text x='24' y='200' font-size='14' fill='#fff' fill-opacity='.85'>Clases {clases[0]['clase']:04d}–{clases[-1]['clase']:04d} · {len(clases)} clases</text></svg>\n")


def main():
    filas = c.leer_plan()
    mods = c.modulos(filas)
    dest = c.RAIZ / "assets"
    (dest / "modulos").mkdir(parents=True, exist_ok=True)
    (dest / "portada.svg").write_text(portada(filas, mods), encoding="utf-8")
    (dest / "mapa-modulos.svg").write_text(mapa(mods), encoding="utf-8")
    (dest / "flujo-clase.svg").write_text(flujo(), encoding="utf-8")
    for n, area, clases in mods:
        (dest / "modulos" / f"modulo-{n:02d}.svg").write_text(tarjeta(n, area, clases), encoding="utf-8")
    print(f"figuras: 3 generales + {len(mods)} tarjetas")


if __name__ == "__main__":
    main()
