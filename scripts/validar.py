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
    filas = c.leer_plan()
    if len(filas) != 1200:
        err.append(f"plan: se esperaban 1200 clases y hay {len(filas)}")
    if [f["clase"] for f in filas] != list(range(1, len(filas) + 1)):
        err.append("plan: la numeración no es 1..N sin saltos")
    mods = c.modulos(filas)
    if [m[0] for m in mods] != list(range(1, 61)):
        err.append("plan: los módulos no son 1..60")
    etapas0 = [f["etapa"] for f in mods[0][2]]
    for n, area, clases in mods:
        if len(clases) != 20:
            err.append(f"módulo {n}: tiene {len(clases)} clases, no 20")
        if [k["etapa"] for k in clases] != etapas0:
            err.append(f"módulo {n}: las etapas no coinciden con las del módulo 1")
        if clases[0]["clase"] != (n - 1) * 20 + 1:
            err.append(f"módulo {n}: la primera clase no es la {(n - 1) * 20 + 1}")
    man = json.loads((R / "manifest.json").read_text(encoding="utf-8"))
    if man.get("clases_troncales") != len(filas) or man.get("modulos") != len(mods):
        err.append("manifest.json: cifras distintas al plan")
    if man.get("version") != c.VERSION:
        err.append(f"manifest.json: versión {man.get('version')} distinta de {c.VERSION}")
    return mods


def validar_datos(err, mods):
    roles = json.loads((R / "data" / "roles.json").read_text(encoding="utf-8"))
    if len(roles) != 21:
        err.append(f"roles: se esperaban 21 y hay {len(roles)}")
    for r in roles:
        for campo in ("competencias", "limites", "documentos", "fuentes"):
            if not r.get(campo):
                err.append(f"roles: «{r['rol']}» sin {campo}")
    rutas = c.leer_rutas()
    if len(rutas) != 22:
        err.append(f"rutas: se esperaban 22 y hay {len(rutas)}")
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
        if v not in c.ESTADOS or not k.isdigit() or not 1 <= int(k) <= 1200:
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
