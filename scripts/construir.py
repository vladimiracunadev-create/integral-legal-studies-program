"""Regenera todo lo derivado del plan: índice, README de módulos, rutas, glosario,
tabla del README, cabeceras de los .md y figuras.

Uso: python scripts/construir.py            (escribe)
     python scripts/construir.py --revisar   (falla si algo está desactualizado)
"""
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as c
import glosarios  # noqa: E402
import catalogo  # noqa: E402
import bloques  # noqa: E402
import clases as redactadas  # noqa: E402

R = c.RAIZ
INI, FIN = "<!-- cabecera:inicio -->", "<!-- cabecera:fin -->"
PINI, PFIN = "<!-- pie:inicio -->", "<!-- pie:fin -->"
SIN_CABECERA = {"README.md", "AGENTS.md", "curriculum/PLAN_DE_CLASES.md"}
CARPETAS_SIN = ("templates/", ".github/", "dist/", "node_modules/")


def md_con_cabecera():
    for p in sorted(R.rglob("*.md")):
        rel = p.relative_to(R).as_posix()
        if rel in SIN_CABECERA or rel.startswith(CARPETAS_SIN) or "/." in rel:
            continue
        yield p, rel


def cifras():
    filas = c.leer_plan()
    return len(filas), len(c.modulos(filas)), len(c.leer_temario()[0])


def cabecera(rel: str, titulo: str) -> str:
    total, nm, _ = cifras()
    sube = "../" * rel.count("/")
    b = lambda etq, val, color, url: f"[![{etq}](https://img.shields.io/badge/{etq}-{val}-{color}?style=flat-square)]({sube}{url})"
    insignias = " ".join([
        b("versión", c.VERSION, "e67e22", "CHANGELOG.md"),
        b("clases", c.NUM(total), "1d4ed8", "curriculum/INDEX.md"),
        b("módulos", str(nm), "7c3aed", "curriculum/INDEX.md"),
        b("jurisdicción", "Chile", "b91c1c", "docs/ALCANCE.md"),
        b("contenido", "CC%20BY--NC--SA%204.0", "3fb950", "LICENSE-CONTENT.md"),
    ])
    nav = (f"[🏠 Inicio]({sube}README.md) · [📋 Clases]({sube}curriculum/INDEX.md) · [🧭 Rutas por rol]({sube}rutas/README.md) · "
           f"[📖 Docs]({sube}docs/README.md) · [🏛️ Fuentes]({sube}docs/FUENTES-OFICIALES.md) · [❓ FAQ]({sube}docs/PREGUNTAS_FRECUENTES.md)")
    return (f"{INI}\n<div align=\"center\">\n\n# {titulo}\n\n**{c.NOMBRE} · {nm} módulos · {c.NUM(total)} clases · Chile**\n\n"
            f"{insignias}\n\n{nav}\n\n</div>\n\n---\n{FIN}\n")


def pie(rel: str) -> str:
    sube = "../" * rel.count("/")
    u = c.REPO
    lema = "**Fuente oficial · vigencia · jurisdicción · contraargumento · trazabilidad**"
    nav = (f"**[Inicio]({sube}README.md)** · **[Índice]({sube}curriculum/INDEX.md)** · **[Rutas por rol]({sube}rutas/README.md)** ·\n"
           f"**[Glosario]({sube}docs/GLOSARIO.md)** · **[Fuentes]({sube}docs/FUENTES-OFICIALES.md)** · **[Reuniones]({sube}docs/GESTION_DE_REUNIONES.md)** · **[Roadmap]({sube}ROADMAP.md)** ·\n"
           f"**[Cambios]({sube}CHANGELOG.md)** · **[Contribuir]({sube}CONTRIBUTING.md)** · **[Seguridad]({sube}SECURITY.md)** ·\n"
           f"**[Soporte]({sube}SUPPORT.md)** · **[Licencias]({sube}LICENSING_AUDIT.md)**")
    cierre = ""
    if rel == "README.md":
        lema = "**Hecho para quien quiere estudiar Derecho en serio, empezando desde donde esté.**"
        nav = (f"[⬆️ Empezar por el índice de clases]({sube}curriculum/INDEX.md) · "
               f"[👋 ¿No sabes por dónde entrar?]({sube}docs/EMPIEZA-AQUI.md) · [🧭 Elige tu rol]({sube}rutas/README.md)")
    return (f"{PINI}\n---\n\n<div align=\"center\">\n\n{lema}\n\n{nav}\n\n<br>\n\n"
            "**¿Te resulta útil? ⭐ Dale una estrella al repo.**\n\n"
            f"[![GitHub stars](https://img.shields.io/github/stars/{u}?style=social)](https://github.com/{u}/stargazers)\n"
            f"[![GitHub forks](https://img.shields.io/github/forks/{u}?style=social)](https://github.com/{u}/network/members)\n"
            "[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)\n\n"
            "<sub>Material de estudio: no sustituye carrera, habilitación ni asesoría jurídica.</sub>\n\n"
            "Hecho con ⚖️ y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)\n\n</div>\n"
            f"{PFIN}\n")


def aplicar_pies():
    n = 0
    for p in sorted(R.rglob("*.md")):
        rel = p.relative_to(R).as_posix()
        if rel == "AGENTS.md" or rel.startswith(CARPETAS_SIN) or "/." in rel:
            continue
        t = p.read_text(encoding="utf-8")
        if PINI in t:
            nuevo = re.sub(re.escape(PINI) + r".*?" + re.escape(PFIN) + r"\n?", lambda _: pie(rel), t, count=1, flags=re.S)
        else:
            nuevo = t.rstrip("\n") + "\n\n" + pie(rel)
        if nuevo != t:
            p.write_text(nuevo, encoding="utf-8", newline="\n")
            n += 1
    return n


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


GRUPOS = [
    ("🧱 Base y academia", ["fundamentos", "academico", "derecho-romano", "comunicacion-persuasion"]),
    ("⚔️ Proceso y justicia penal", ["litigacion", "fiscalia", "defensa-penal", "abogado-de-victimas", "judicatura", "policia-investigativa", "perito", "criminalistica"]),
    ("📘 Privado, familia y fe pública", ["civil", "familia", "notarial", "arbitro-mediador"]),
    ("💼 Empresa, trabajo y finanzas", ["laboral", "corporativo", "compliance", "tributario", "financiero", "propiedad-intelectual", "abogado-in-house", "inspector-del-trabajo", "previsional", "tercer-sector", "liquidador-concursal"]),
    ("🏢 Estado, política y sectores", ["administrativo", "abogado-municipal", "abogado-del-estado", "juez-policia-local", "asesor-legislativo", "electoral-politico", "politicas-publicas", "justicia-militar-defensa", "emergencias-proteccion-civil", "regulador-sectorial", "ambiental", "recursos-naturales-pesca", "sanitario"]),
    ("✊ Derechos, igualdad y sociedad", ["derechos-humanos", "pueblos-indigenas", "genero-no-discriminacion", "defensor-ninez", "abogado-migratorio"]),
    ("🌎 Internacional", ["internacional"]),
    ("💻 Gestión y tecnología", ["gestion-judicial", "legaltech"]),
]


def lista_rutas(carpeta: str = "rutas/"):
    rutas = {r["id"]: r for r in c.leer_rutas()}
    ids = [i for _, g in GRUPOS for i in g]
    assert sorted(ids) == sorted(rutas), f"GRUPOS no coincide con data/rutas.json: {set(ids) ^ set(rutas)}"
    out = []
    for titulo, g in GRUPOS:
        out += [f"### {titulo}", ""]
        for i in g:
            r = rutas[i]
            mods = ", ".join(f"{m:02d}" for m in r["modulos"])
            out.append(f"- {r['emoji']} **[{r['nombre']}]({carpeta}{i}.md)** → Módulos {mods} · {r['para'][0].lower() + r['para'][1:]}.")
        out.append("")
    return "\n".join(out)


def rutas_indice(mods):
    rutas = c.leer_rutas()
    nom = {n: a for n, a, _ in mods}
    out = ["# 🧭 Rutas sugeridas por rol", "",
           "El programa es amplio y **no todas las clases son para todos a la vez**. Estas rutas ordenan el recorrido según el rol al que apuntas: "
           "qué módulos hacer, en qué orden, qué clases mirar primero, con qué laboratorios practicar y qué evidencia entregar. "
           "Todas parten de una **base común**: módulos [01](../curriculum/modulos/modulo-01.md), [08](../curriculum/modulos/modulo-08.md), "
           "[09](../curriculum/modulos/modulo-09.md) y [82](../curriculum/modulos/modulo-82.md).", "",
           "> Leyenda: 📚 módulo · 🔑 clases clave · 🧪 laboratorio · 🎯 evidencia de aprendizaje · 🏛️ acceso y habilitación.", ">",
           "> ⚖️ Una ruta es una guía de lectura, **no un título ni una habilitación**. Los requisitos para ejercer un rol los fija la ley y se verifican en la fuente oficial.", "",
           "## 🗂️ Elige tu rol", "", lista_rutas(""), "",
           "## 📐 Qué trae cada guía", "",
           "| Sección | Para qué sirve |", "|---|---|",
           "| 🧭 Qué es y por qué importa | Entender el rol y lo que el programa no puede darte |",
           "| 🗓️ Un día en el puesto | Ver tareas reales |",
           "| 🧠 Qué necesitas saber | Conocimiento jurídico, fuentes y habilidades |",
           "| 🗺️ Tu ruta en el programa | Módulos núcleo en orden, clases clave, ampliación, práctica y evidencia |",
           "| 🏛️ Acceso, habilitación y vías | Cómo se llega al rol (siempre a verificar en fuente oficial) |",
           "| ⚖️ Límites y ética del rol | Qué no puede hacer y qué sesgos vigilar |",
           "| ❌ Mitos | Errores frecuentes sobre el rol |",
           "| 🚀 Siguientes pasos | Qué hacer esta semana |", "",
           "## 🧮 Matriz: qué módulos usa cada rol", "",
           "Una fila por módulo; las columnas son las rutas que lo incluyen.", ""]
    out += ["| Módulo | Rutas |", "|---|---|"]
    rm = rutas_de_modulo(rutas)
    for n in sorted(nom):
        rs = " · ".join(f"[{r['nombre']}]({r['id']}.md)" for r in rm.get(n, []))
        out.append(f"| [{n:02d} · {nom[n]}](../curriculum/modulos/modulo-{n:02d}.md) | {rs or '—'} |")
    out += ["", "## 🔗 Ver también", "",
            "- [Empieza aquí](../docs/EMPIEZA-AQUI.md) · [Guía del estudiante](../docs/GUIA_DEL_ESTUDIANTE.md) · [Guía del formador](../docs/GUIA_DEL_FORMADOR.md)",
            "- [Roles del sistema judicial](../data/roles.json): competencias, límites y documentos de cada actor",
            "- [Laboratorios](../labs/LABORATORIOS.md) · [Casos](../cases/CASOS_Y_CARPETAS.md) · [Rúbrica](../assessments/RUBRICA.md)"]
    return "\n".join(out) + "\n"


def rutas_de_modulo(rutas):
    d = {}
    for r in rutas:
        for m in r["modulos"]:
            d.setdefault(m, []).append(r)
    return d


def tabla_modulos(mods, estados):
    tem = c.leer_temario()[1]
    out = ["| # | Módulo | Bloque | Clases | Redactadas |", "|:-:|---|:-:|:-:|:-:|"]
    for n, area, clases in mods:
        hechas = sum(1 for k in clases if c.estado_de(k["clase"], estados) != "planificada")
        out.append(f"| {n:02d} | [{area}](curriculum/modulos/modulo-{n:02d}.md) | {tem[n]['bloque']} | {len(clases)} | {hechas}/{len(clases)}{' ✅' if hechas == len(clases) else ''} |")
    return "\n".join(out)


def indice(mods, estados):
    total, nm, nb = cifras()
    tem = c.leer_temario()[1]
    rm = rutas_de_modulo(c.leer_rutas())
    out = [f"# 📋 Índice de las {c.NUM(total)} clases", "",
           "![Mapa de los módulos](../assets/mapa-modulos.svg)", "",
           f"{nm} módulos en {nb} bloques. Cada módulo tiene las clases que su materia requiere, más tres de cierre (laboratorio, evaluación e integración). "
           "Generado desde [`temario/`](temario/). Estados: `planificada` → `borrador` → `verificada` → `vigente` ([roadmap](../ROADMAP.md)).", ""]
    for b in c.leer_temario()[0]:
        out += [f"## Bloque {b['letra']} · {b['nombre']}", "", f"_{b['desc']}_", "",
                "| # | Módulo | Clases | Desde–hasta | Rutas |", "|:-:|---|:-:|:-:|---|"]
        for n, area, clases in mods:
            if n in b["modulos"]:
                rs = ", ".join(f"[{r['nombre']}](../rutas/{r['id']}.md)" for r in rm.get(n, [])) or "—"
                out.append(f"| {n:02d} | [{area}](modulos/modulo-{n:02d}.md) | {len(clases)} | {clases[0]['clase']}–{clases[-1]['clase']} | {rs} |")
        out.append("")
    return "\n".join(out)


def modulo(n, area, clases, mods, estados, rm):
    letra, bnombre, _ = c.bloque_de(n)
    m = c.leer_temario()[1][n]
    prev = f"[← Módulo {n - 1:02d}](modulo-{n - 1:02d}.md)" if n > 1 else "⛔ primer módulo"
    nxt = f"[Módulo {n + 1:02d} →](modulo-{n + 1:02d}.md)" if n < len(mods) else "último módulo ⛔"
    nav = f"{prev} · [📘 Bloque {letra}](../bloques/{letra}/README.md) · [📚 Todos los bloques](../bloques/README.md) · [🏠 README principal](../../README.md) · {nxt}"
    rs = "\n".join(f"- [{r['nombre']}](../../rutas/{r['id']}.md)" for r in rm.get(n, [])) or "- Ninguna ruta lo incluye todavía."
    filas = "\n".join(f"| {k['clase']} | {'[' + k['titulo'] + '](../clases/' + k['clase'].split('-')[0] + '/' + k['clase'] + '.md)' if redactadas.ruta_clase(k['clase']).is_file() else k['titulo']} | {'cierre' if k['tipo'] == 'cierre' else 'contenido'} | {c.estado_de(k['clase'], estados)} |" for k in clases)
    cierre = [k for k in clases if k["titulo"] == "Evaluación aplicada"][0]["clase"]
    lab = [k for k in clases if k["titulo"].startswith("Laboratorio")][0]["clase"]
    if m["prereqs"]:
        previos = "\n".join(f"- [Módulo {x:02d} · {mods[x - 1][1]}](modulo-{x:02d}.md)" for x in m["prereqs"])
    else:
        previos = "Ninguno."
    explic = bloques.texto_modulo(n, clases)
    glos = glosarios.seccion_modulo(n, glosarios.cargar()[0])
    return f"""# Módulo {n:02d} · {area}

![Módulo {n:02d}](../../assets/modulos/modulo-{n:02d}.svg)

**Bloque {letra} · {bnombre}** · {len(clases)} clases ({len(clases) - 3} de contenido y 3 de cierre) · Clases {clases[0]['clase']}–{clases[-1]['clase']} · Jurisdicción principal: Chile

{nav}

## 🎯 Objetivo

{m['objetivo']}

{explic}
## 🧩 Prerrequisitos

{previos}

## 📚 Clases

Cada clase se redacta conforme al [estándar de clase profunda](../../docs/ESTANDAR_CLASE_PROFUNDA.md).

| Clase | Título | Tipo | Estado |
|:-:|---|---|---|
{filas}

{glos}## 🧪 Práctica y cierre

- **Laboratorio adversarial:** clase {lab}. Incluye una trampa (dato falso, cita inventada o prueba débil) que hay que detectar.
- **Evaluación aplicada:** clase {cierre}, con la [rúbrica de 100 puntos](../../assessments/RUBRICA.md).
- **Laboratorios del programa:** [21 laboratorios](../../labs/LABORATORIOS.md).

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
           f"{len(rutas)} rutas por rol. Cada una tiene su **[guía completa](../rutas/README.md)** con día a día, conocimientos, módulos en orden, clases clave, práctica y evidencia. "
           "Generado desde [`data/rutas.json`](../data/rutas.json).", "",
           "| Ruta | Módulos | Clases |", "|---|:-:|:-:|"]
    por = {}
    for n, a, cl in mods:
        por[n] = len(cl)
    for r in rutas:
        out.append(f"| {r['emoji']} [{r['nombre']}](../rutas/{r['id']}.md) | {len(r['modulos'])} | {sum(por[m] for m in r['modulos'])} |")
    out.append("")
    for r in rutas:
        out += [f"## {r['emoji']} {r['nombre']}", "", f"**Para:** {r['para']}. [Guía completa →](../rutas/{r['id']}.md)", "", "| Módulo | Tema |", "|:-:|---|"]
        out += [f"| [{m:02d}](../curriculum/modulos/modulo-{m:02d}.md) | {nom[m]} |" for m in r["modulos"]]
        out.append("")
    out.append("> Una ruta es una guía de lectura, no un título ni una habilitación. Ver [alcance](ALCANCE.md).")
    return "\n".join(out) + "\n"


def reemplazar_bloque(ruta: Path, marca: str, contenido: str):
    t = ruta.read_text(encoding="utf-8")
    a, b = f"<!-- {marca}:inicio -->", f"<!-- {marca}:fin -->"
    if a not in t:
        return
    nuevo = re.sub(re.escape(a) + r".*?" + re.escape(b), lambda _: f"{a}\n{contenido}\n{b}", t, flags=re.S)
    if nuevo != t:
        ruta.write_text(nuevo, encoding="utf-8", newline="\n")


def plan_csv(filas):
    import io
    s = io.StringIO()
    w = csv.writer(s, lineterminator="\n")
    w.writerow(["clase", "modulo", "bloque", "modulo_titulo", "tema", "tipo"])
    for f in filas:
        w.writerow([f["clase"], f["modulo"], f["bloque"], f["area"], f["titulo"], f["tipo"]])
    return s.getvalue()


def plan_md(mods):
    total, nm, _ = cifras()
    out = [f"# Plan de clases ({c.NUM(total)} clases en {nm} módulos)", "",
           "Generado desde [`temario/`](temario/). Para editar el temario, cambia los archivos de `temario/` y ejecuta `python run.py construir`.", ""]
    for n, area, clases in mods:
        out += [f"## {n:02d}. {area}", ""]
        out += [f"- **Clase {k['clase']}:** {k['titulo']}" for k in clases]
        out.append("")
    return "\n".join(out)


def bloque_cifras(filas, mods):
    total, nm, nb = cifras()
    return (f"## **{c.NUM(total)} clases · {nm} módulos · {nb} bloques**\n\n"
            f"[![Clases](https://img.shields.io/badge/clases-{c.NUM(total)}%20·%20{nm}%20módulos-1d4ed8?style=for-the-badge)](curriculum/INDEX.md)")


def escribir_manifest(filas, mods):
    import json
    ruta = R / "manifest.json"
    m = json.loads(ruta.read_text(encoding="utf-8"))
    for k in ("clases_troncales",):
        m.pop(k, None)
    m.update(nombre=c.NOMBRE, version=c.VERSION, clases=len(filas), modulos=len(mods),
             bloques=len(c.leer_temario()[0]), rutas=len(c.leer_rutas()))
    escribir(ruta, json.dumps(m, ensure_ascii=False, indent=2) + "\n")


def main(revisar=False):
    import generar_figuras
    filas = c.leer_plan()
    mods = c.modulos(filas)
    estados = c.leer_estados()
    rutas = c.leer_rutas()
    rm = rutas_de_modulo(rutas)
    # .revision/ queda fuera: son borradores ignorados por Git que pueden cambiar mientras se construye
    generados = lambda: (p for p in R.rglob("*") if p.is_file() and not {".git", ".revision"} & set(p.parts))
    antes = {p: p.read_bytes() for p in generados()}
    escribir(R / "curriculum" / "INDEX.md", indice(mods, estados))
    escribir(R / "curriculum" / "plan_clases.csv", plan_csv(filas))
    escribir(R / "curriculum" / "PLAN_DE_CLASES.md", plan_md(mods))
    for n, area, clases in mods:
        escribir(R / "curriculum" / "modulos" / f"modulo-{n:02d}.md", modulo(n, area, clases, mods, estados, rm))
    escribir(R / "docs" / "RUTAS_DE_APRENDIZAJE.md", rutas_md(mods, rutas))
    escribir(R / "rutas" / "README.md", rutas_indice(mods))
    reemplazar_bloque(R / "README.md", "rutas-rol", lista_rutas("rutas/"))
    regs = catalogo.cargar()
    if regs:
        escribir(R / "docs" / "CATALOGO_ACTUACIONES.md", catalogo.catalogo_md(regs))
        escribir(R / "docs" / "MATRIZ_TRAZABILIDAD.md", catalogo.trazabilidad_md(regs) + catalogo.requisitos_md())
        escribir(R / "docs" / "GLOSARIO_BILINGUE.md", catalogo.bilingue_md(regs))
        escribir(R / "data" / "catalogo" / "catalogo.csv", catalogo.csv_texto(regs))
    for ruta, texto in bloques.paginas(filas).items():
        escribir(ruta, texto)
    for ruta, texto in {**bloques.figuras(filas), **bloques.figuras_modulos(filas)}.items():
        escribir(ruta, texto)
    reemplazar_bloque(R / "README.md", "bloques", bloques.tabla_readme(filas, c.leer_temario()[1]))
    for ruta, texto in redactadas.figuras(filas).items():
        escribir(ruta, texto)
    redactadas.aplicar_navegacion(filas)
    terminos, vocab = glosarios.cargar()
    for ruta, texto in glosarios.adicionales(terminos, vocab).items():
        escribir(ruta, texto)
    escribir(R / "docs" / "GLOSARIO_SIMPLE.md", glosarios.simple_md(terminos))
    escribir(R / "docs" / "GLOSARIO_JURIDICO.md", glosarios.juridico_md(terminos))
    escribir(R / "docs" / "VOCABULARIO_FORENSE.md", glosarios.vocabulario_md(vocab))
    reemplazar_bloque(R / "README.md", "modulos", tabla_modulos(mods, estados))
    reemplazar_bloque(R / "README.md", "cifras", bloque_cifras(filas, mods))
    escribir_manifest(filas, mods)
    generar_figuras.main()
    aplicar_cabeceras()
    aplicar_pies()
    cambios = [p for p in generados() if antes.get(p) != p.read_bytes()]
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
