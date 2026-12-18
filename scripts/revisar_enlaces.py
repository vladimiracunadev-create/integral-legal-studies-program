"""Revisa los enlaces externos de los .md (https) y escribe un informe en Markdown.

Uso: python scripts/revisar_enlaces.py [informe.md]
Código de salida: 0 todo bien, 1 hay enlaces rotos. Un 403/429 o error de red se informa como «no concluyente».
"""
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
UA = "Mozilla/5.0 (compatible; revisor-de-enlaces)"


def recolectar():
    urls = {}
    for p in sorted(RAIZ.rglob("*.md")):
        if ".git" in p.parts or "dist" in p.parts:
            continue
        for u in re.findall(r"https?://[^\s)<>\]\"]+", p.read_text(encoding="utf-8")):
            u = u.rstrip(".,;")
            if "shields.io" in u or "github.com/vladimiracunadev-create" in u or "localhost" in u:
                continue
            urls.setdefault(u, set()).add(p.relative_to(RAIZ).as_posix())
    return urls


def comprobar(url):
    for metodo in ("HEAD", "GET"):
        try:
            req = urllib.request.Request(url, method=metodo, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=20) as r:
                return url, "ok", r.status
        except urllib.error.HTTPError as e:
            if e.code in (403, 429, 405, 999):
                if metodo == "HEAD":
                    continue
                return url, "dudoso", e.code
            if metodo == "HEAD" and e.code in (400, 404, 501):
                continue
            return url, "roto", e.code
        except Exception as e:  # red, DNS, TLS
            if metodo == "GET":
                return url, "dudoso", type(e).__name__
    return url, "dudoso", "?"


def main(salida=None):
    urls = recolectar()
    with ThreadPoolExecutor(8) as ex:
        res = list(ex.map(comprobar, sorted(urls)))
    rotos = [r for r in res if r[1] == "roto"]
    dudosos = [r for r in res if r[1] == "dudoso"]
    out = ["## Revisión de enlaces externos", "", f"{len(res)} enlaces · {len(rotos)} rotos · {len(dudosos)} no concluyentes", ""]
    if rotos:
        out += ["### Rotos", "", "| Enlace | Estado | Aparece en |", "|---|---|---|"]
        out += [f"| {u} | {s} | {', '.join(sorted(urls[u]))} |" for u, _, s in rotos]
        out.append("")
    if dudosos:
        out += ["### No concluyentes (bloqueo, límite o red)", ""] + [f"- {u} ({s})" for u, _, s in dudosos] + [""]
    texto = "\n".join(out)
    if salida:
        Path(salida).write_text(texto, encoding="utf-8")
    print(texto)
    return 1 if rotos else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else None))
