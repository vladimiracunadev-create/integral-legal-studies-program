"""Valida las guías de rutas por rol (rutas/*.md) contra el plan y data/rutas.json.

Uso: python scripts/validar_rutas.py [id-de-ruta ...]
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as c  # noqa: E402

R = c.RAIZ
SECCIONES = ["Qué es y por qué importa", "Un día en el puesto", "Qué necesitas saber", "Tu ruta en el programa",
             "Acceso, habilitación y vías", "Límites y ética del rol", "Mitos", "Siguientes pasos"]


def validar(ids=None, err=None):
    err = [] if err is None else err
    filas = {f["clase"]: f for f in c.leer_plan()}
    rutas = c.leer_rutas()
    for r in rutas:
        if ids and r["id"] not in ids:
            continue
        p = R / "rutas" / f"{r['id']}.md"
        if not p.is_file():
            err.append(f"rutas: falta rutas/{r['id']}.md")
            continue
        t = p.read_text(encoding="utf-8")
        pre = f"rutas/{r['id']}.md"
        for s in SECCIONES:
            if not re.search(r"^## .*" + re.escape(s), t, re.M):
                err.append(f"{pre}: falta la sección «{s}»")
        for m in r["modulos"]:
            if f"modulo-{m:02d}.md" not in t:
                err.append(f"{pre}: no enlaza el módulo núcleo {m:02d}")
        for m in re.finditer(r"\[(\d{4}) · ([^\]]+)\]\(([^)]*modulo-(\d+)\.md)\)", t):
            n, titulo, _, mod = int(m[1]), m[2].strip(), m[3], int(m[4])
            f = filas.get(n)
            if not f:
                err.append(f"{pre}: la clase {n:04d} no existe")
            elif f["modulo"] != mod:
                err.append(f"{pre}: la clase {n:04d} es del módulo {f['modulo']:02d}, no del {mod:02d}")
            elif f["titulo"] != titulo:
                err.append(f"{pre}: la clase {n:04d} se llama «{f['titulo']}», no «{titulo}»")
        for m in re.finditer(r"\]\(([^)\s]+)\)", re.sub(r"```.*?```", "", t, flags=re.S)):
            d = m[1]
            if re.match(r"([a-z]+:|#)", d):
                continue
            if not (p.parent / unquote(d.split("#")[0])).resolve().exists():
                err.append(f"{pre}: enlace roto {d}")
        if re.search(r"\b(salario|sueldo|remuneraci[oó]n de)\b", t, re.I):
            err.append(f"{pre}: menciona salarios (no se publican cifras)")
        if re.search(r"art[ií]culo\s+\d|\bley\s+(n[°ºo.]*\s*)?\d[\d.]*", t, re.I):
            err.append(f"{pre}: cita número de ley o artículo (verificar y quitar)")
        if len(t.splitlines()) < 60:
            err.append(f"{pre}: demasiado corta")
    return err


if __name__ == "__main__":
    e = validar(set(sys.argv[1:]) or None)
    print("\n".join(e) if e else "rutas OK")
    sys.exit(1 if e else 0)
