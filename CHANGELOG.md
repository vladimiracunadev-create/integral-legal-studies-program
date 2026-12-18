<!-- cabecera:inicio -->
<div align="center">

# 📝 Cambios

**Integral Legal Studies Program · 60 módulos · 1.200 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-1.200-1d4ed8?style=flat-square)](curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-60-7c3aed?style=flat-square)](curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) · [📋 Clases](curriculum/INDEX.md) · [🧭 Rutas](docs/RUTAS_DE_APRENDIZAJE.md) · [📖 Docs](docs/README.md) · [🏛️ Fuentes](docs/FUENTES-OFICIALES.md) · [❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

[← README principal](README.md) · [Roadmap](ROADMAP.md)

El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y el versionado es [SemVer](https://semver.org/lang/es/).

## [0.2.0] — 2026-12-18

### Agregado
- **Gobernanza y licencias:** `LICENSE` (MIT), `LICENSE-CONTENT.md` (CC BY-NC-SA 4.0), `DATA_LICENSES.md`, `ASSET_LICENSES.md`, `THIRD_PARTY_NOTICES.md`, `TRADEMARKS.md`, `LICENSING_AUDIT.md`, `NOTICE`, `CITATION.cff`.
- **Comunidad:** `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, `SECURITY_AND_ETHICS.md`, `SUPPORT.md`, `AGENTS.md`, plantillas de issues y de pull request.
- **Guías:** `docs/` con empieza aquí, guía del estudiante y del formador, método, competencias, ética, preguntas frecuentes, arquitectura, alcance, validación, pruebas y fuentes oficiales.
- **Rutas:** 22 rutas con sus módulos en `data/rutas.json` y `docs/RUTAS_DE_APRENDIZAJE.md`.
- **Currículo navegable:** `curriculum/INDEX.md` y un README por cada uno de los 60 módulos, generados desde el CSV.
- **Visual:** portada, mapa de módulos, flujo de clase y una tarjeta SVG por módulo, originales.
- **Roles:** `data/roles.json` con competencias, límites, documentos y fuentes de los 21 roles.
- **Agentes:** 8 perfiles de apoyo en `agents/` (opcionales, solo texto).
- **Herramientas:** `run.py`, `scripts/` (construir, validar, figuras, enlaces), `tests/` y sitio web con MkDocs.
- **CI/CD:** workflows de pruebas, sitio en GitHub Pages, revisión mensual de enlaces y lint de Markdown.

### Cambiado
- `README.md` rehecho con portada, insignias, navegación, etapas y rutas.
- Plantillas, rúbrica, laboratorios, casos, fuentes, método y matriz de cobertura ampliados.
- `manifest.json` pasa de `0.1-planificacion` a `0.2.0`.

### Sin cambios
- La numeración de las 1.200 clases y los 60 módulos.

## [0.1] — 2026-10-02

- Plan base: 1.200 clases en 60 módulos, estándar de clase profunda, plantillas, fuentes, laboratorios y rutas.
