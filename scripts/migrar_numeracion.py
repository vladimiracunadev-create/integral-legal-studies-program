"""Corre la numeración curricular para insertar un módulo nuevo sin perder contenido.

Uso:
    python scripts/migrar_numeracion.py            # simulación: informa y no escribe
    python scripts/migrar_numeracion.py --aplicar  # ejecuta y deja el manifiesto

Inserta el módulo INSERTADO: cada módulo desde ese número sube en uno y el componente
de clase se conserva (03-01 → 04-01). Se ejecuta una sola vez: si el manifiesto existe,
no hace nada. Para recuperar el estado anterior: git checkout <commit_base> (el
manifiesto lo registra).
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as c  # noqa: E402

R = c.RAIZ
INSERTADO = 3
ULTIMO = 95
FECHA = "2026-12-29"
MANIFIESTO = R / "data" / "migraciones" / f"{FECHA}-insercion-modulo-{INSERTADO:02d}.json"
INFORME = R / "docs" / "MIGRACION_MODULO_03.md"

# Archivos derivados: los reescribe `python run.py construir`, no se tocan aquí.
GENERADOS = ("assets/", "curriculum/modulos/", "curriculum/INDEX.md", "curriculum/PLAN_DE_CLASES.md",
             "curriculum/plan_clases.csv", "curriculum/bloques/", "data/catalogo/catalogo.csv",
             "docs/CATALOGO_ACTUACIONES.md", "docs/MATRIZ_TRAZABILIDAD.md", "docs/GLOSARIO",
             "docs/VOCABULARIO_FORENSE.md", "docs/glosarios/", "docs/RUTAS_DE_APRENDIZAJE.md", "manifest.json", "data/migraciones/",
             "scripts/migrar_numeracion.py", "tests/test_migracion.py")
# Documentos históricos: su texto no cambia; solo se reapuntan los enlaces.
HISTORICOS = ("CHANGELOG.md", "PROMPT-MAESTRO.md", "docs/LICENSING_HISTORY.md")
# Archivos donde un «NN-NN» con forma de rango es un puntaje de rúbrica o un rango de artículos.
RANGOS_NO_CLASE = re.compile(
    r"curriculum/clases/(02/02-08|03/03-(0[6-9]|10)|06/06-13|07/07-0[2-5]|18/18-(0\d|1[0-8])|20/20-0[13]|"
    r"23/23-(0[1-9]|1\d|2[0-8]|3[01])|24/24-0[5789]|26/26-(0\d|10)|29/29-(06|17))\.md$")
COLUMNAS_MODULO = ("docs/MATRIZ_COBERTURA.md", "docs/PROGRAMA.md", "docs/AUDITORIA_LEYCHILE.md")

CODIGO = re.compile(r"(?:(?<![\w.\-/])|(?<=\\n))(\d{2})-(\d{2})(?![\d]|-\d|[^\W\d])")
RUTAS = (re.compile(r"modulo-(\d{2})(?!\d)"), re.compile(r"clases/(\d{2})/"), re.compile(r"clase-(\d{2})-\d{2}"),
         re.compile(r"(?<!\d)(\d{2})-\d{2}(?=\.md|\.json|/fig)"))
TEXTO_ENLACE = re.compile(r"\[(\d{2})\]\([^)\s]*modulo-\1\.md")
MENCION = re.compile(
    r"[Mm]ódulos?[\s\*_]+\d{1,2}(?!\d)(?:\s*(?:,|y|e|o|a|al|–|—|-)\s*(?:el |los )?\d{1,2}(?![\d]|\.\d|-\d| (?:clases|puntos|días|meses|años)))*")
LISTA_JSON = re.compile(r'"modulos"\s*:\s*\[([\d,\s]*)\]')
UNO_JSON = re.compile(r'"modulo"\s*:\s*"?(\d+)')
CLAVE_BLOQUE = re.compile(r'"(\d{2,3})"\s*:\s*\{')
NUMERO = re.compile(r"\d+")


def nuevo_modulo(n: int) -> int:
    return n + 1 if INSERTADO <= n <= ULTIMO else n


def nueva_clase(cid: str) -> str:
    return f"{nuevo_modulo(int(cid[:2])):02d}{cid[2:]}"


def tramos(rel: str, texto: str, clases_validas: set, mod=None, rangos=None, historicos=HISTORICOS, niveles=None) -> dict:
    """{(inicio, fin): nuevo} de cada número de módulo que debe subir. Un tramo se anota una sola vez."""
    out = {}
    mod = mod or nuevo_modulo
    rangos = rangos or RANGOS_NO_CLASE

    def marcar(ini, fin):
        crudo = texto[ini:fin]
        n = int(crudo)
        if mod(n) != n:
            out[(ini, fin)] = f"{mod(n):02d}" if len(crudo) == 2 else str(mod(n))

    def marcar_todos(ini, fin):
        for m in NUMERO.finditer(texto, ini, fin):
            marcar(m.start(), m.end())

    for patron in RUTAS:
        for m in patron.finditer(texto):
            marcar(*m.span(1))
    if rel in historicos:
        return out
    for m in TEXTO_ENLACE.finditer(texto):
        marcar(*m.span(1))
    rubrica = bool(rangos.search(rel))
    for m in CODIGO.finditer(texto):
        mm, nn = int(m[1]), int(m[2])
        if m[0] not in clases_validas:
            continue
        antes = texto[max(0, m.start() - 24):m.start()]
        if re.search(r"pp\.\s*$", antes) or (niveles and niveles.search(antes)):
            continue
        if rubrica and mm < nn <= mm + 14 and not re.search(r"[Cc]lases?[\s\*_«(]+$", antes):
            continue
        marcar(*m.span(1))
    for m in MENCION.finditer(texto):
        marcar_todos(*m.span())
    if rel.endswith(".json"):
        for m in LISTA_JSON.finditer(texto):
            marcar_todos(*m.span(1))
        for m in UNO_JSON.finditer(texto):
            marcar(*m.span(1))
    if rel.startswith("data/bloques/"):
        for m in CLAVE_BLOQUE.finditer(texto):
            marcar(*m.span(1))
    if rel == "data/auditoria/leychile.json":
        for m in re.finditer(r'"(\d{1,2}(?:\s*(?:,|–)\s*\d{1,2})*)"', texto):
            marcar_todos(*m.span(1))
    if rel.startswith("curriculum/temario/"):
        for m in re.finditer(r"^## (\d{2}) ·", texto, re.M):
            marcar(*m.span(1))
        for m in re.finditer(r"^Prerrequisitos:(.*)$", texto, re.M):
            marcar_todos(*m.span(1))
    if rel in COLUMNAS_MODULO:
        pos, columnas = 0, None
        for linea in texto.split("\n"):
            if linea.startswith("|"):
                celdas = list(re.finditer(r"[^|]*\|", linea[1:]))
                if columnas is None:
                    columnas = [i for i, k in enumerate(celdas) if "Módulo" in k[0]]
                else:
                    for i in columnas:
                        if i < len(celdas) and re.fullmatch(r"\s*\d{1,2}(\s*(,|–|y)\s*\d{1,2})*\s*\|", celdas[i][0]):
                            marcar_todos(pos + 1 + celdas[i].start(), pos + 1 + celdas[i].end())
            else:
                columnas = None
            pos += len(linea) + 1
    return out


def aplicar_tramos(texto: str, cambios: dict) -> str:
    for (ini, fin), nuevo in sorted(cambios.items(), reverse=True):
        texto = texto[:ini] + nuevo + texto[fin:]
    return texto


def versionados():
    salida = subprocess.check_output(["git", "-C", str(R), "ls-files", "-z"]).decode()
    return [f for f in salida.split("\0") if f]


def destino(rel: str) -> str:
    """Ruta nueva de un archivo cuyo nombre lleva el número de módulo."""
    for patron in (r"^curriculum/clases/(\d\d)/(\d\d)-(\d\d)\.md$", r"^data/clases/(\d\d)-(\d\d)\.json$",
                   r"^assets/clases/(\d\d)-(\d\d)/", r"^data/modulos/(\d\d)\.json$"):
        m = re.match(patron, rel)
        if m:
            trozo = m[0]
            nuevo = re.sub(r"(?<=/)\d\d(?=[-/.])", lambda x: f"{nuevo_modulo(int(x[0])):02d}", trozo)
            return nuevo + rel[len(trozo):]
    return rel


def huella(texto: str) -> str:
    """Huella del cuerpo de una clase con las cifras neutralizadas: detecta cualquier cambio de redacción."""
    cuerpo = re.sub(r"<!-- (nav|cabecera|pie):inicio -->.*?<!-- \1:fin -->", "", texto, flags=re.S)
    return hashlib.sha256(re.sub(r"\d+", "#", cuerpo).encode()).hexdigest()


def main(aplicar: bool) -> int:
    if MANIFIESTO.exists():
        print(f"Ya aplicada: existe {MANIFIESTO.relative_to(R)}. No se desplaza dos veces.")
        return 0
    if subprocess.check_output(["git", "-C", str(R), "status", "--porcelain", "--", "curriculum", "data"]).strip():
        print("Hay cambios sin confirmar en curriculum/ o data/. Confirma o descarta antes de migrar.")
        return 1
    base = subprocess.check_output(["git", "-C", str(R), "rev-parse", "HEAD"]).decode().strip()
    filas, estados = c.leer_plan(), c.leer_estados()
    _, mods = c.leer_temario()
    if len(mods) != ULTIMO:
        print(f"Se esperaban {ULTIMO} módulos y hay {len(mods)}.")
        return 1
    validas = {f["clase"] for f in filas}
    archivos = versionados()
    movimientos = {f: destino(f) for f in archivos if destino(f) != f}
    colisiones = [d for d, n in Counter(movimientos.values()).items() if n > 1]
    colisiones += [d for d in movimientos.values() if (R / d).exists() and d not in movimientos]
    if colisiones:
        print("Colisiones de destino:", colisiones[:10])
        return 1

    nuevos, cifras = {}, 0
    for rel in archivos:
        if rel.startswith(GENERADOS) or not rel.endswith((".md", ".json", ".py", ".yml", ".cff")):
            continue
        texto = (R / rel).read_bytes().decode("utf-8")
        cambios = tramos(rel, texto, validas)
        if cambios:
            nuevos[rel] = aplicar_tramos(texto, cambios)
            cifras += len(cambios)
    print(f"Base {base[:7]} · {len(movimientos)} archivos se mueven · {len(nuevos)} se reescriben · {cifras} números suben")
    if not aplicar:
        print("Simulación: no se escribió nada.")
        return 0

    huellas = {f["clase"]: huella((R / f"curriculum/clases/{f['clase'][:2]}/{f['clase']}.md").read_text(encoding="utf-8"))
               for f in filas if (R / f"curriculum/clases/{f['clase'][:2]}/{f['clase']}.md").exists()}
    for rel, texto in nuevos.items():
        (R / rel).write_bytes(texto.encode("utf-8"))
    # Dos fases por una carpeta temporal: ningún destino puede pisar un origen aún sin mover.
    tmp = R / ".migracion_tmp"
    tmp.mkdir()
    for i, origen in enumerate(movimientos):
        shutil.move(R / origen, tmp / str(i))
    for i, nuevo in enumerate(movimientos.values()):
        (R / nuevo).parent.mkdir(parents=True, exist_ok=True)
        if (R / nuevo).exists():
            raise RuntimeError(f"no se sobrescribe {nuevo}")
        shutil.move(tmp / str(i), R / nuevo)
    tmp.rmdir()
    for carpeta in sorted([*(R / "curriculum" / "clases").iterdir(), *(R / "assets" / "clases").iterdir()]):
        if carpeta.is_dir() and not any(carpeta.iterdir()):
            carpeta.rmdir()
    est = R / "curriculum" / "estado.json"
    previos = json.loads(est.read_text(encoding="utf-8"))
    if previos:
        est.write_text(json.dumps({nueva_clase(k): v for k, v in previos.items()}, ensure_ascii=False, indent=2) + "\n",
                       encoding="utf-8")

    registro = []
    for f in filas:
        viejo, nuevo = f["clase"], nueva_clase(f["clase"])
        ruta = R / f"curriculum/clases/{nuevo[:2]}/{nuevo}.md"
        redactada = viejo in huellas
        ok = (huella(ruta.read_text(encoding="utf-8")) == huellas[viejo]) if redactada else not ruta.exists()
        registro.append({
            "id_anterior": viejo, "id_nuevo": nuevo, "titulo": f["titulo"],
            "ruta_anterior": f"curriculum/clases/{viejo[:2]}/{viejo}.md" if redactada else None,
            "ruta_nueva": f"curriculum/clases/{nuevo[:2]}/{nuevo}.md" if redactada else None,
            "estado_anterior": c.estado_de(viejo, estados), "estado_posterior": c.estado_de(viejo, estados),
            "verificacion": "conservada" if ok else "REVISAR"})
    MANIFIESTO.parent.mkdir(parents=True, exist_ok=True)
    MANIFIESTO.write_text(json.dumps({
        "fecha": FECHA, "commit_base": base, "modulo_insertado": INSERTADO,
        "modulos": [{"anterior": n, "nuevo": nuevo_modulo(n), "titulo": m["titulo"], "bloque": m["bloque"],
                     "clases_contenido": len(m["temas"])} for n, m in mods.items()],
        "archivos_movidos": len(movimientos), "archivos_reescritos": sorted(nuevos), "clases": registro,
    }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    malas = [r for r in registro if r["verificacion"] != "conservada"]
    print(f"Aplicada. {len(registro)} clases en el manifiesto; {len(huellas)} redactadas; {len(malas)} por revisar.")
    return 1 if malas else 0


if __name__ == "__main__":
    sys.exit(main("--aplicar" in sys.argv[1:]))
