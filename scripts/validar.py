"""Valida el programa: plan, módulos, datos, enlaces y archivos generados.

Uso: python scripts/validar.py
Sale con código 1 si hay errores.
"""
import csv
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as c  # noqa: E402

R = c.RAIZ


def validar_plan(err):
    bloques, tem = c.leer_temario()
    filas = c.leer_plan()
    if not filas:
        err.append("plan: vacío")
    if [f["clase"] for f in filas] != list(range(1, len(filas) + 1)):
        err.append("plan: la numeración no es 1..N sin saltos")
    mods = c.modulos(filas)
    if [m[0] for m in mods] != list(range(1, len(mods) + 1)):
        err.append("temario: los módulos no son 1..N sin saltos")
    letras = [b["letra"] for b in bloques]
    if letras != sorted(set(letras)) or letras[0] != "A":
        err.append(f"temario: bloques mal ordenados o repetidos: {letras}")
    contados = [n for b in bloques for n in b["modulos"]]
    if contados != sorted(contados):
        err.append("temario: los módulos no siguen el orden de los bloques")
    vistos = {}
    for n, m in tem.items():
        if not m["objetivo"]:
            err.append(f"módulo {n}: sin objetivo")
        if len(m["temas"]) < 5:
            err.append(f"módulo {n}: menos de 5 temas")
        if any(p >= n or p not in tem for p in m["prereqs"]):
            err.append(f"módulo {n}: prerrequisitos inválidos {m['prereqs']}")
        if len(set(m["temas"])) != len(m["temas"]):
            err.append(f"módulo {n}: temas repetidos")
        for tema in m["temas"]:
            if re.search(r"\b(ley|decreto)\s*(n[°ºo.]*\s*)?\d", tema, re.I) or re.search(r"art[ií]culo\s+\d", tema, re.I):
                err.append(f"módulo {n}: el tema cita número de ley o artículo (verificar en fuente): {tema}")
            vistos.setdefault(tema.lower(), []).append(n)
    for tema, ns in vistos.items():
        if len(ns) > 1:
            err.append(f"tema repetido en los módulos {ns}: {tema}")
    man = json.loads((R / "manifest.json").read_text(encoding="utf-8"))
    if man.get("clases") != len(filas) or man.get("modulos") != len(mods) or man.get("bloques") != len(bloques):
        err.append("manifest.json: cifras distintas al plan (ejecuta python run.py construir)")
    if man.get("version") != c.VERSION:
        err.append(f"manifest.json: versión {man.get('version')} distinta de {c.VERSION}")
    return mods


def validar_datos(err, mods):
    roles = json.loads((R / "data" / "roles.json").read_text(encoding="utf-8"))
    nombres = [r["rol"] for r in roles]
    if len(set(nombres)) != len(nombres):
        err.append("roles: hay roles repetidos")
    for r in roles:
        for campo in ("competencias", "limites", "documentos", "fuentes"):
            if not r.get(campo):
                err.append(f"roles: «{r['rol']}» sin {campo}")
    rutas = c.leer_rutas()
    guias = {q.stem for q in (R / "rutas").glob("*.md")} - {"README"}
    if guias != {r["id"] for r in rutas}:
        err.append(f"rutas: guías y data/rutas.json no coinciden: {guias ^ {r['id'] for r in rutas}}")
    ids = [r["id"] for r in rutas]
    if len(set(ids)) != len(ids):
        err.append("rutas: ids repetidos")
    validos = {m[0] for m in mods}
    for r in rutas:
        malos = [m for m in r["modulos"] if m not in validos]
        if malos:
            err.append(f"rutas: «{r['id']}» cita módulos inexistentes {malos}")
    with open(R / "data" / "glosario_semilla.csv", encoding="utf-8-sig", newline="") as f:
        terminos = [x["termino"] for x in csv.DictReader(f)]
    if len(set(terminos)) != len(terminos):
        err.append("glosario: términos duplicados")
    for k, v in c.leer_estados().items():
        if v not in c.ESTADOS or not k.isdigit() or not 1 <= int(k) <= len(c.leer_plan()):
            err.append(f"estado.json: entrada inválida {k}: {v}")


def validar_enlaces(err):
    patron = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
    for p in sorted(R.rglob("*.md")):
        rel = p.relative_to(R)
        if ".git" in rel.parts or "dist" in rel.parts:
            continue
        texto = re.sub(r"```.*?```", "", p.read_text(encoding="utf-8"), flags=re.S)
        for m in patron.finditer(texto):
            dest = m.group(1)
            if re.match(r"([a-z]+:|#|mailto:)", dest):
                continue
            ruta = unquote(dest.split("#")[0])
            if not ruta:
                continue
            if not (p.parent / ruta).resolve().exists():
                err.append(f"enlace roto en {rel}: {dest}")


def main():
    err = []
    mods = validar_plan(err)
    validar_datos(err, mods)
    validar_enlaces(err)
    import validar_rutas
    validar_rutas.validar(None, err)
    r = subprocess.run([sys.executable, str(R / "scripts" / "construir.py"), "--revisar"], capture_output=True, text=True)
    if r.returncode:
        err.append("archivos generados desactualizados: ejecuta python run.py construir")
        err.append(r.stdout.strip())
    if err:
        print(f"❌ {len(err)} problema(s):")
        for e in err:
            print(" -", e)
        return 1
    print(f"✅ Plan y datos válidos: {len(mods)} módulos, {sum(len(m[2]) for m in mods)} clases, enlaces y generados al día.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
