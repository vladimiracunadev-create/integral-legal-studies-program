<!-- cabecera:inicio -->
<div align="center">

# 🌐 Sitio web

**Integral Legal Studies Program · 83 módulos · 1.362 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-1.362-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-83-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](../docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas](../docs/RUTAS_DE_APRENDIZAJE.md) · [📖 Docs](../docs/README.md) · [🏛️ Fuentes](../docs/FUENTES-OFICIALES.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

El sitio se genera con [MkDocs Material](https://squidfunnel.github.io/mkdocs-material/) a partir de los mismos `.md` del repositorio, sin duplicar contenido.

```bash
pip install 'mkdocs-material==9.6.*' 'mkdocs<2'
python web/preparar.py
cd dist/sitio && mkdocs serve
```

`web/preparar.py` copia los documentos publicables, convierte las alertas de GitHub (`> [!NOTE]`) y reescribe los enlaces: lo que no entra al sitio (CSV, JSON, scripts) apunta a GitHub. Se publica con [`pages.yml`](../.github/workflows/pages.yml).

<!-- pie:inicio -->

---

<div align="center">

[⬆️ Volver arriba](#) · [🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas](../docs/RUTAS_DE_APRENDIZAJE.md) · [🤝 Contribuir](../CONTRIBUTING.md) · [📜 Licencias](../LICENSE-CONTENT.md)

**Integral Legal Studies Program** · © 2026 Vladimir Acuña · Contenido CC BY-NC-SA 4.0 · Código MIT

<sub>Material de estudio: no sustituye carrera, habilitación ni asesoría jurídica.</sub>

</div>
<!-- pie:fin -->
