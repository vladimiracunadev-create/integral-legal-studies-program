"""Regenera todo lo derivado del plan: índice, README de módulos, rutas, glosario,
tabla del README, cabeceras de los .md y figuras.

Uso: python scripts/construir.py            (escribe)
     python scripts/construir.py --revisar   (falla si algo está desactualizado)
"""
import csv
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as c  # noqa: E402

R = c.RAIZ
INI, FIN = "<!-- cabecera:inicio -->", "<!-- cabecera:fin -->"
SIN_CABECERA = {"README.md", "AGENTS.md", "curriculum/PLAN_1200_CLASES.md"}
CARPETAS_SIN = ("templates/", ".github/", "dist/", "node_modules/")


def md_con_cabecera():
    for p in sorted(R.rglob("*.md")):
        rel = p.relative_to(R).as_posix()
        if rel in SIN_CABECERA or rel.startswith(CARPETAS_SIN) or "/." in rel:
            continue
        yield p, rel


def cabecera(rel: str, titulo: str) -> str:
    sube = "../" * rel.count("/")
    b = lambda etq, val, color, url: f"[![{etq}](https://img.shields.io/badge/{etq}-{val}-{color}?style=flat-square)]({sube}{url})"
    insignias = " ".join([
        b("versión", c.VERSION, "e67e22", "CHANGELOG.md"),
        b("clases", "1.200", "1d4ed8", "curriculum/INDEX.md"),
        b("módulos", "60", "7c3aed", "curriculum/INDEX.md"),
        b("jurisdicción", "Chile", "b91c1c", "docs/ALCANCE.md"),
        b("contenido", "CC%20BY--NC--SA%204.0", "3fb950", "LICENSE-CONTENT.md"),
    ])
    nav = (f"[🏠 Inicio]({sube}README.md) · [📋 Clases]({sube}curriculum/INDEX.md) · [🧭 Rutas]({sube}docs/RUTAS_DE_APRENDIZAJE.md) · "
           f"[📖 Docs]({sube}docs/README.md) · [🏛️ Fuentes]({sube}docs/FUENTES-OFICIALES.md) · [❓ FAQ]({sube}docs/PREGUNTAS_FRECUENTES.md)")
    return (f"{INI}\n<div align=\"center\">\n\n# {titulo}\n\n**{c.NOMBRE} · 60 módulos · 1.200 clases · Chile**\n\n"
            f"{insignias}\n\n{nav}\n\n</div>\n\n---\n{FIN}\n")


def aplicar_cabeceras():
    n = 0
    for p, rel in md_con_cabecera():
        t = p.read_text(encoding="utf-8")
        if INI in t:
            m = re.search(re.escape(INI) + r".*?\n# (.+?)\n", t, re.S)
            titulo = m.group(1) if m else p.stem
            nuevo = re.sub(re.escape(INI) + r".*?" + re.escape(FIN) + r"\n", lambda _: cabecera(rel, titulo), t, count=1, flags=re.S)
        else:
            m = re.search(r"^# (.+)$", t, re.M)
            if not m:
                continue
            nuevo = t[:m.start()] + cabecera(rel, m.group(1)) + t[m.end() + 1:]
        if nuevo != t:
            p.write_text(nuevo, encoding="utf-8", newline="\n")
            n += 1
    return n


def escribir(ruta: Path, texto: str):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    if not ruta.exists() or ruta.read_text(encoding="utf-8") != texto:
        ruta.write_text(texto, encoding="utf-8", newline="\n")


def rutas_de_modulo(rutas):
    d = {}
    for r in rutas:
        for m in r["modulos"]:
            d.setdefault(m, []).append(r)
    return d


def tabla_modulos(mods, estados):
    out = ["| # | Módulo | Bloque | Clases | Estado |", "|:-:|---|:-:|:-:|---|"]
    for n, area, clases in mods:
        letra, _, _ = c.bloque_de(n)
        hechas = sum(1 for k in clases if c.estado_de(k["clase"], estados) != "planificada")
        out.append(f"| {n:02d} | [{area}](curriculum/modulos/modulo-{n:02d}.md) | {letra} | {clases[0]['clase']}–{clases[-1]['clase']} | {hechas}/{len(clases)} en redacción o más |")
    return "\n".join(out)


def indice(mods, estados):
    out = ["# 📋 Índice de las 1.200 clases", "",
           "![Mapa de los 60 módulos](../assets/mapa-modulos.svg)", "",
           "Generado desde [`plan_1200_clases.csv`](plan_1200_clases.csv). Estados: `planificada` → `borrador` → `verificada` → `vigente` ([roadmap](../ROADMAP.md)).", ""]
    for letra, nombre, rango, _ in c.BLOQUES:
        out += [f"## Bloque {letra} · {nombre}", "", "| # | Módulo | Clases | Rutas |", "|:-:|---|:-:|---|"]
        rm = rutas_de_modulo(c.leer_rutas())
        for n, area, clases in mods:
            if n in rango:
                rs = ", ".join(r["nombre"] for r in rm.get(n, [])) or "—"
                out.append(f"| {n:02d} | [{area}](modulos/modulo-{n:02d}.md) | {clases[0]['clase']}–{clases[-1]['clase']} | {rs} |")
        out.append("")
    return "\n".join(out)


def modulo(n, area, clases, mods, estados, rm):
    letra, bnombre, _ = c.bloque_de(n)
    prev = f"[← Módulo {n - 1:02d}](modulo-{n - 1:02d}.md)" if n > 1 else ""
    nxt = f"[Módulo {n + 1:02d} →](modulo-{n + 1:02d}.md)" if n < len(mods) else ""
    rs = "\n".join(f"- [{r['nombre']}](../../docs/RUTAS_DE_APRENDIZAJE.md#{r['id']})" for r in rm.get(n, [])) or "- Ninguna ruta lo incluye todavía."
    filas = "\n".join(f"| {k['clase']:04d} | {k['etapa']} | {c.estado_de(k['clase'], estados)} |" for k in clases)
    cierre = [k for k in clases if k["etapa"] == "Evaluación aplicada"][0]["clase"]
    lab = [k for k in clases if k["etapa"] == "Laboratorio adversarial"][0]["clase"]
    previos = "Ninguno." if n == 1 else ("Módulos 01 a 08 (bloque A), salvo los del propio bloque." if letra != "A" else f"Los módulos anteriores del bloque A (01–{n - 1:02d}).")
    return f"""# Módulo {n:02d} · {area}

![Módulo {n:02d}](../../assets/modulos/modulo-{n:02d}.svg)

**Bloque {letra} · {bnombre}** · Clases {clases[0]['clase']:04d}–{clases[-1]['clase']:04d} · Jurisdicción principal: Chile

{prev} {"·" if prev and nxt else ""} {nxt}

## 🎯 Qué se trabaja

El módulo recorre su materia con las 20 etapas del [estándar de clase profunda](../../docs/ESTANDAR_CLASE_PROFUNDA.md): desde el mapa y las fuentes hasta el laboratorio adversarial, la evaluación y la actualización.

**Estructura de cada clase:** {clases[0]['estructura_profunda']}.

## 🧩 Prerrequisitos sugeridos

{previos}

## 📚 Las 20 clases

| Clase | Etapa | Estado |
|:-:|---|---|
{filas}

## 🧪 Práctica y cierre

- **Laboratorio adversarial:** clase {lab:04d}. Incluye una trampa (dato falso, cita inventada o prueba débil) que hay que detectar.
- **Evaluación aplicada:** clase {cierre:04d}, con la [rúbrica de 100 puntos](../../assessments/RUBRICA.md).
- **Laboratorios del programa:** [20 laboratorios](../../labs/LABORATORIOS.md).

## 🧭 Rutas que incluyen este módulo

{rs}

## ✅ Antes de dar por estudiada una clase

1. Verificaste cada norma y cada fallo en [fuente oficial](../../docs/FUENTES-OFICIALES.md), con fecha de consulta.
2. Separaste hechos acreditados, alegaciones y decisiones.
3. Declaraste el uso de IA ([plantilla](../../templates/DECLARACION_USO_IA.md)).

> ⚖️ Material de estudio; no sustituye carrera, habilitación ni asesoría jurídica. Las clases en estado `planificada` aún no tienen texto: ver el [roadmap](../../ROADMAP.md).
"""


def rutas_md(mods, rutas):
    nom = {n: a for n, a, _ in mods}
    out = ["# 🧭 Rutas de aprendizaje", "",
           "22 rutas por perfil profesional. Cada una indica sus módulos; recórrelos en el orden numérico. Generado desde [`data/rutas.json`](../data/rutas.json).", "",
           "| Ruta | Módulos | Clases |", "|---|:-:|:-:|"]
    for r in rutas:
        out.append(f"| [{r['nombre']}](#{r['id']}) | {len(r['modulos'])} | {len(r['modulos']) * 20} |")
    out.append("")
    for r in rutas:
        out += [f'<a id="{r["id"]}"></a>', "", f"## {r['nombre']}", "", f"**Para:** {r['para']}.", "", "| Módulo | Tema |", "|:-:|---|"]
        out += [f"| [{m:02d}](../curriculum/modulos/modulo-{m:02d}.md) | {nom[m]} |" for m in r["modulos"]]
        out.append("")
    out.append("> Una ruta es una guía de lectura, no un título ni una habilitación. Ver [alcance](ALCANCE.md).")
    return "\n".join(out) + "\n"


def glosario_md():
    with open(R / "data" / "glosario_semilla.csv", encoding="utf-8-sig", newline="") as f:
        filas = list(csv.DictReader(f))
    ver = sum(1 for x in filas if x["estado"] != "pendiente")
    out = ["# 📖 Glosario", "",
           f"**{len(filas)} términos semilla** · {ver} con definición verificada · {len(filas) - ver} pendientes. Fuente: [`data/glosario_semilla.csv`](../data/glosario_semilla.csv).", "",
           "Una definición solo pasa de `pendiente` a `verificada` cuando tiene fuente oficial o doctrinal citada. No se rellena de memoria ni con IA.", "",
           "| Término | Estado | Definición |", "|---|---|---|"]
    for x in filas:
        d = x["definicion_simple"] if x["estado"] != "pendiente" else "_Por desarrollar con fuente verificada._"
        out.append(f"| **{x['termino']}** | {x['estado']} | {d} |")
    return "\n".join(out) + "\n"


def reemplazar_bloque(ruta: Path, marca: str, contenido: str):
    t = ruta.read_text(encoding="utf-8")
    a, b = f"<!-- {marca}:inicio -->", f"<!-- {marca}:fin -->"
    if a not in t:
        return
    nuevo = re.sub(re.escape(a) + r".*?" + re.escape(b), lambda _: f"{a}\n{contenido}\n{b}", t, flags=re.S)
    if nuevo != t:
        ruta.write_text(nuevo, encoding="utf-8", newline="\n")


def main(revisar=False):
    import generar_figuras
    filas = c.leer_plan()
    mods = c.modulos(filas)
    estados = c.leer_estados()
    rutas = c.leer_rutas()
    rm = rutas_de_modulo(rutas)
    antes = {p: p.read_bytes() for p in R.rglob("*") if p.is_file() and ".git" not in p.parts}
    escribir(R / "curriculum" / "INDEX.md", indice(mods, estados))
    for n, area, clases in mods:
        escribir(R / "curriculum" / "modulos" / f"modulo-{n:02d}.md", modulo(n, area, clases, mods, estados, rm))
    escribir(R / "docs" / "RUTAS_DE_APRENDIZAJE.md", rutas_md(mods, rutas))
    escribir(R / "docs" / "GLOSARIO.md", glosario_md())
    reemplazar_bloque(R / "README.md", "modulos", tabla_modulos(mods, estados))
    generar_figuras.main()
    aplicar_cabeceras()
    cambios = [p for p in R.rglob("*") if p.is_file() and ".git" not in p.parts and antes.get(p) != p.read_bytes()]
    if revisar:
        if cambios:
            print("Desactualizado. Ejecuta: python run.py construir")
            for p in cambios[:20]:
                print(" -", p.relative_to(R))
            return 1
        print("Todo está al día.")
        return 0
    print(f"construir: {len(cambios)} archivos actualizados")
    return 0


if __name__ == "__main__":
    sys.exit(main("--revisar" in sys.argv))
