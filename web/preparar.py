"""Prepara el sitio web a partir de los mismos .md del repositorio.

Uso: python web/preparar.py   -> deja dist/sitio/ con docs/ y mkdocs.yml
Solo biblioteca estándar. MkDocs se ejecuta después (ver web/README.md).
"""
import posixpath
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "sitio"
REPO = "https://github.com/vladimiracunadev-create/integral-legal-studies-program"
SITE = "https://vladimiracunadev-create.github.io/integral-legal-studies-program/"
CARPETAS = ["agents", "assessments", "assets", "cases", "curriculum", "docs", "labs", "paths", "rutas", "sources", "templates"]
EXTRA = {"CHANGELOG.md", "ROADMAP.md", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md", "SECURITY_AND_ETHICS.md",
         "SUPPORT.md", "INSTALL.md", "PROMPT-MAESTRO.md", "LICENSE-CONTENT.md", "DATA_LICENSES.md", "ASSET_LICENSES.md",
         "THIRD_PARTY_NOTICES.md", "TRADEMARKS.md", "LICENSING_AUDIT.md"}
ALERTAS = {"NOTE": "note", "TIP": "tip", "IMPORTANT": "info", "WARNING": "warning", "CAUTION": "danger"}


def publicada(ruta: str) -> bool:
    if ruta == "README.md" or ruta in EXTRA:
        return True
    return ruta.split("/")[0] in CARPETAS and ruta.endswith((".md", ".svg", ".png"))


def destino_sitio(ruta: str) -> str:
    return "index.md" if ruta == "README.md" else ruta


def reescribir_enlace(destino: str, origen: str, raiz: Path = ROOT) -> str:
    if re.match(r"([a-z]+:|#)", destino):
        return destino
    camino, sep, ancla = destino.partition("#")
    ruta = posixpath.normpath(posixpath.join(posixpath.dirname(origen), unquote(camino)))
    if (raiz / ruta).is_dir():
        indice = "README.md" if ruta == "." else f"{ruta}/README.md"
        if publicada(indice) and (raiz / indice).is_file():
            return posixpath.relpath(destino_sitio(indice), posixpath.dirname(destino_sitio(origen)) or ".") + sep + ancla
        return f"{REPO}/tree/main/{'' if ruta == '.' else ruta}"
    if publicada(ruta):
        return posixpath.relpath(destino_sitio(ruta), posixpath.dirname(destino_sitio(origen)) or ".") + sep + ancla
    return f"{REPO}/blob/main/{ruta}{sep}{ancla}"


def convertir(texto: str, origen: str, raiz: Path = ROOT) -> str:
    salida, valla, alerta = [], None, False
    for linea in texto.split("\n"):
        marca = re.match(r"\s*(`{3,}|~{3,})", linea)
        if valla:
            salida.append(linea)
            if marca and marca[1].startswith(valla) and linea.strip() == marca[1]:
                valla = None
            continue
        if marca:
            valla = marca[1]
            salida.append(linea)
            continue
        if alerta:
            if linea.startswith(">"):
                salida.append("    " + re.sub(r"^> ?", "", linea))
                continue
            alerta = False
        a = re.match(r"> \[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$", linea)
        if a:
            salida += ["", f"!!! {ALERTAS[a[1]]}", ""]
            alerta = True
            continue
        linea = re.sub(r"(\]\()([^)\s]+)(\))", lambda m: m[1] + reescribir_enlace(m[2], origen, raiz) + m[3], linea)
        salida.append(linea)
    return "\n".join(salida)


MKDOCS = f"""site_name: Integral Legal Studies Program
site_description: Programa integral de Derecho, justicia y práctica jurídica. Chile.
site_url: {SITE}
repo_url: {REPO}
repo_name: integral-legal-studies-program
docs_dir: docs
site_dir: html
use_directory_urls: false
theme:
  name: material
  language: es
  palette:
    - scheme: default
      primary: indigo
      toggle: {{icon: material/weather-night, name: Modo oscuro}}
    - scheme: slate
      primary: indigo
      toggle: {{icon: material/weather-sunny, name: Modo claro}}
  features: [navigation.top, search.highlight, content.code.copy]
plugins: [search]
markdown_extensions:
  - tables
  - admonition
  - attr_list
  - md_in_html
  - toc: {{permalink: true}}
  - pymdownx.details
  - pymdownx.superfences:
      custom_fences:
        - name: mermaid
          class: mermaid
          format: !!python/name:pymdownx.superfences.fence_code_format
"""


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    docs = OUT / "docs"
    docs.mkdir(parents=True)
    n = 0
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith((".git", "dist/")) or not publicada(rel):
            continue
        dst = docs / destino_sitio(rel)
        dst.parent.mkdir(parents=True, exist_ok=True)
        if rel.endswith(".md"):
            dst.write_text(convertir(p.read_text(encoding="utf-8"), rel), encoding="utf-8")
        else:
            shutil.copy2(p, dst)
        n += 1
    (OUT / "mkdocs.yml").write_text(MKDOCS, encoding="utf-8")
    print(f"sitio preparado: {n} archivos en {OUT}")


if __name__ == "__main__":
    sys.exit(main())
