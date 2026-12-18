#!/usr/bin/env python3
"""Punto de entrada: python run.py [validar|construir|resumen|enlaces]"""
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ / "scripts"))


def resumen():
    import comun as c
    filas = c.leer_plan()
    est = c.leer_estados()
    cuenta = {e: 0 for e in c.ESTADOS}
    for f in filas:
        cuenta[c.estado_de(f["clase"], est)] += 1
    print(f"{c.NOMBRE} v{c.VERSION}")
    print(f"{len(filas)} clases · {len(c.modulos(filas))} módulos · {len(c.leer_rutas())} rutas")
    for e, n in cuenta.items():
        print(f"  {e:12} {n:5}")


def main(argv):
    orden = argv[1] if len(argv) > 1 else "resumen"
    if orden == "resumen":
        return resumen()
    scripts = {"validar": "validar.py", "construir": "construir.py", "enlaces": "revisar_enlaces.py"}
    if orden not in scripts:
        print(__doc__)
        return 2
    return subprocess.call([sys.executable, str(RAIZ / "scripts" / scripts[orden]), *argv[2:]])


if __name__ == "__main__":
    sys.exit(main(sys.argv) or 0)
