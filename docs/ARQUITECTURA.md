<!-- cabecera:inicio -->
<div align="center">

# 🏗️ Arquitectura del repositorio

**Integral Legal Studies Program · 83 módulos · 1.362 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-1.362-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-83-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](../docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas](../docs/RUTAS_DE_APRENDIZAJE.md) · [📖 Docs](../docs/README.md) · [🏛️ Fuentes](../docs/FUENTES-OFICIALES.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

```mermaid
flowchart LR
    CSV["curriculum/plan_clases.csv<br/>fuente de verdad"] --> B["scripts/construir.py"]
    RUT["data/rutas.json"] --> B
    B --> IDX["curriculum/INDEX.md"]
    B --> MOD["curriculum/modulos/*.md"]
    B --> SVG["assets/*.svg"]
    B --> RR["docs/RUTAS_DE_APRENDIZAJE.md"]
    B --> HDR["cabeceras de los .md"]
    CSV --> V["scripts/validar.py"]
    V --> CI["GitHub Actions"]
    MOD --> W["web/preparar.py → MkDocs → GitHub Pages"]
```

## Carpetas

| Carpeta | Contenido | Licencia |
|---|---|---|
| `curriculum/` | Plan en CSV y Markdown, índice y un README por módulo | CC BY-NC-SA |
| `docs/` | Guías, método, ética, fuentes y estándares | CC BY-NC-SA |
| `cases/`, `labs/`, `paths/`, `assessments/`, `sources/` | Casos, laboratorios, rutas, evaluación y fuentes | CC BY-NC-SA |
| `templates/` | Fichas y plantillas reutilizables | MIT |
| `agents/` | Perfiles de IA de apoyo (solo texto) | MIT |
| `data/` | Glosario, roles y rutas | CC BY-NC-SA |
| `assets/` | Gráficos SVG generados | CC BY-NC-SA |
| `scripts/`, `tests/`, `web/`, `run.py`, `.github/` | Herramientas y CI | MIT |

## Principio

**El CSV es la fuente de verdad.** Los índices, READMEs de módulo, figuras y rutas se **generan**; no se editan a mano.

<!-- pie:inicio -->

---

<div align="center">

[⬆️ Volver arriba](#) · [🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas](../docs/RUTAS_DE_APRENDIZAJE.md) · [🤝 Contribuir](../CONTRIBUTING.md) · [📜 Licencias](../LICENSE-CONTENT.md)

**Integral Legal Studies Program** · © 2026 Vladimir Acuña · Contenido CC BY-NC-SA 4.0 · Código MIT

<sub>Material de estudio: no sustituye carrera, habilitación ni asesoría jurídica.</sub>

</div>
<!-- pie:fin -->
