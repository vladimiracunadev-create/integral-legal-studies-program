"""Segunda renumeración: cuatro módulos nuevos y clases agregadas a módulos existentes.

Uso:
    python scripts/migrar_ampliacion.py            # simulación
    python scripts/migrar_ampliacion.py --aplicar  # ejecuta y deja el manifiesto

Los módulos suben según cuántas inserciones tengan antes. En los módulos que reciben
clases, las nuevas van tras la última de contenido: solo se corren las 3 de cierre.
El temario nuevo se escribe después; este script solo mueve lo que ya existe.
"""
import json
import re
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comun as c  # noqa: E402
import migrar_numeracion as base  # noqa: E402

R = c.RAIZ
FECHA = "2026-12-29"
MANIFIESTO = R / "data" / "migraciones" / f"{FECHA}-ampliacion-4-modulos.json"
ULTIMO = 96
# Numeración anterior: cada módulo nuevo entra antes de este número.
INSERTAR_ANTES = (10, 18, 27, 48)
# Numeración anterior del módulo -> clases de contenido que se le agregan.
CLASES_NUEVAS = {2: 3, 4: 3, 11: 1, 13: 1, 14: 2, 19: 2, 20: 3, 21: 1, 22: 2, 23: 1, 24: 2, 25: 1, 27: 2,
                 36: 2, 37: 2, 44: 1, 45: 3, 52: 2, 55: 1, 58: 3, 60: 1, 62: 2, 77: 3, 81: 2, 88: 3, 92: 3}
RANGOS_NO_CLASE = re.compile(
    r"curriculum/clases/(02/02-08|04/04-(0[6-9]|10)|07/07-13|08/08-0[2-5]|19/19-(0\d|1[0-8])|21/21-0[13]|"
    r"24/24-(0[1-9]|1\d|2[0-8]|3[01])|25/25-0[5789]|27/27-(0\d|10)|30/30-(06|17))\.md$")
HISTORICOS = base.HISTORICOS + ("docs/MIGRACION_MODULO_03.md",)
GENERADOS = base.GENERADOS + ("scripts/migrar_ampliacion.py",)
# Celda de puntaje de una rúbrica: «| Básico | 11-15 |» no es un código de clase.
NIVELES = re.compile(r"(Sobresaliente|Destacado|Logrado|Competente|Básico|Elemental|Insuficiente|Inicial|Suficiente|"
                     r"Adecuado|Excelente|Bueno|Medio|Correcto|Intermedio|Avanzado|Deficiente|Regular|Parcial)\**\s*\|\s*\**$")
CODIGO_EN_RUTA = re.compile(r"(?:clase-|(?<![\d]))(\d{2})-(\d{2})(?=\.md|\.json|/fig)|clase-(\d{2})-(\d{2})")


def nuevo_modulo(n: int) -> int:
    return n + sum(1 for p in INSERTAR_ANTES if p <= n) if n <= ULTIMO else n


def mapa_cierres(mods) -> dict:
    """{clase de cierre anterior: número de clase nuevo} en los módulos que crecen."""
    out = {}
    for n, k in CLASES_NUEVAS.items():
        total = len(mods[n]["temas"])
        for i in range(total + 1, total + 4):
            out[f"{n:02d}-{i:02d}"] = f"{i + k:02d}"
    return out


def nueva_clase(cid: str, cierres: dict) -> str:
    mm, nn = cid.split("-")
    return f"{nuevo_modulo(int(mm)):02d}-{cierres.get(cid, nn)}"


def tramos_cierre(rel: str, texto: str, cierres: dict) -> dict:
    out = {}
    for m in CODIGO_EN_RUTA.finditer(texto):
        g = 1 if m[1] else 3
        cid = f"{m[g]}-{m[g + 1]}"
        if cid in cierres:
            out[m.span(g + 1)] = cierres[cid]
    if rel in HISTORICOS:
        return out
    rubrica = bool(RANGOS_NO_CLASE.search(rel))
    for m in base.CODIGO.finditer(texto):
        if m[0] not in cierres:
            continue
        antes = texto[max(0, m.start() - 24):m.start()]
        if re.search(r"pp\.\s*$", antes) or NIVELES.search(antes):
            continue
        a, b = int(m[1]), int(m[2])
        if rubrica and a < b <= a + 14 and not re.search(r"[Cc]lases?[\s\*_«(]+$", antes):
            continue
        out[m.span(2)] = cierres[m[0]]
    return out


def destino(rel: str, cierres: dict) -> str:
    m = re.match(r"^(curriculum/clases/)(\d\d)/(\d\d-\d\d)(\.md)$", rel)
    if m:
        cid = nueva_clase(m[3], cierres)
        return f"{m[1]}{cid.split('-')[0]}/{cid}{m[4]}"
    m = re.match(r"^(data/clases/|assets/clases/)(\d\d-\d\d)([./].*)$", rel)
    if m:
        return m[1] + nueva_clase(m[2], cierres) + m[3]
    m = re.match(r"^data/modulos/(\d\d)\.json$", rel)
    if m:
        return f"data/modulos/{nuevo_modulo(int(m[1])):02d}.json"
    return rel


def reescribir(rel: str, texto: str, validas: set, cierres: dict):
    cambios = tramos_cierre(rel, texto, cierres)
    texto = base.aplicar_tramos(texto, cambios)
    validas_tras = validas | {f"{k.split('-')[0]}-{v}" for k, v in cierres.items()}
    modulos = base.tramos(rel, texto, validas_tras, mod=nuevo_modulo, rangos=RANGOS_NO_CLASE, historicos=HISTORICOS, niveles=NIVELES)
    return base.aplicar_tramos(texto, modulos), len(cambios), len(modulos)


def main(aplicar: bool) -> int:
    if MANIFIESTO.exists():
        print(f"Ya aplicada: existe {MANIFIESTO.relative_to(R)}. No se desplaza dos veces.")
        return 0
    if subprocess.check_output(["git", "-C", str(R), "status", "--porcelain", "--", "curriculum", "data"]).strip():
        print("Hay cambios sin confirmar en curriculum/ o data/. Confirma o descarta antes de migrar.")
        return 1
    commit = subprocess.check_output(["git", "-C", str(R), "rev-parse", "HEAD"]).decode().strip()
    filas, estados = c.leer_plan(), c.leer_estados()
    _, mods = c.leer_temario()
    if len(mods) != ULTIMO:
        print(f"Se esperaban {ULTIMO} módulos y hay {len(mods)}.")
        return 1
    cierres = mapa_cierres(mods)
    validas = {f["clase"] for f in filas}
    archivos = base.versionados()
    movimientos = {f: destino(f, cierres) for f in archivos if destino(f, cierres) != f}
    colisiones = [d for d, n in Counter(movimientos.values()).items() if n > 1]
    colisiones += [d for d in movimientos.values() if (R / d).exists() and d not in movimientos]
    if colisiones:
        print("Colisiones de destino:", colisiones[:10])
        return 1

    nuevos, n_cierre, n_modulo = {}, 0, 0
    for rel in archivos:
        if rel.startswith(GENERADOS) or not rel.endswith((".md", ".json", ".py", ".yml", ".cff")):
            continue
        texto = (R / rel).read_bytes().decode("utf-8")
        salida, a, b = reescribir(rel, texto, validas, cierres)
        if salida != texto:
            nuevos[rel] = salida
            n_cierre, n_modulo = n_cierre + a, n_modulo + b
    print(f"Base {commit[:7]} · {len(movimientos)} archivos se mueven · {len(nuevos)} se reescriben · "
          f"{n_modulo} números de módulo y {n_cierre} de clase de cierre suben")
    if not aplicar:
        print("Simulación: no se escribió nada.")
        return 0

    def ruta_de(cid):
        return f"curriculum/clases/{cid.split('-')[0]}/{cid}.md"

    huellas = {f["clase"]: base.huella((R / ruta_de(f["clase"])).read_text(encoding="utf-8"))
               for f in filas if (R / ruta_de(f["clase"])).exists()}
    for rel, texto in nuevos.items():
        (R / rel).write_bytes(texto.encode("utf-8"))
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
    for carpeta in [*(R / "curriculum" / "clases").iterdir(), *(R / "assets" / "clases").iterdir()]:
        if carpeta.is_dir() and not any(carpeta.iterdir()):
            carpeta.rmdir()
    est = R / "curriculum" / "estado.json"
    previos = json.loads(est.read_text(encoding="utf-8"))
    if previos:
        est.write_text(json.dumps({nueva_clase(k, cierres): v for k, v in previos.items()}, ensure_ascii=False,
                                  indent=2) + "\n", encoding="utf-8")

    registro = []
    for f in filas:
        viejo, nuevo = f["clase"], nueva_clase(f["clase"], cierres)
        redactada = viejo in huellas
        ruta = R / ruta_de(nuevo)
        ok = base.huella(ruta.read_text(encoding="utf-8")) == huellas[viejo] if redactada else not ruta.exists()
        registro.append({
            "id_anterior": viejo, "id_nuevo": nuevo, "titulo": f["titulo"],
            "ruta_anterior": ruta_de(viejo) if redactada else None,
            "ruta_nueva": ruta_de(nuevo) if redactada else None,
            "estado_anterior": c.estado_de(viejo, estados), "estado_posterior": c.estado_de(viejo, estados),
            "verificacion": "conservada" if ok else "REVISAR"})
    MANIFIESTO.write_text(json.dumps({
        "fecha": FECHA, "commit_base": commit, "insertar_antes": list(INSERTAR_ANTES),
        "clases_nuevas_por_modulo_anterior": CLASES_NUEVAS,
        "modulos": [{"anterior": n, "nuevo": nuevo_modulo(n), "titulo": m["titulo"], "bloque": m["bloque"],
                     "clases_contenido": len(m["temas"])} for n, m in mods.items()],
        "archivos_movidos": len(movimientos), "archivos_reescritos": sorted(nuevos), "clases": registro,
    }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    malas = [r for r in registro if r["verificacion"] != "conservada"]
    print(f"Aplicada. {len(registro)} clases en el manifiesto; {len(huellas)} redactadas; {len(malas)} por revisar.")
    return 1 if malas else 0


if __name__ == "__main__":
    sys.exit(main("--aplicar" in sys.argv[1:]))
