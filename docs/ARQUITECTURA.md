<!-- cabecera:inicio -->
<div align="center">

# 🏗️ Arquitectura del repositorio

**Integral Legal Studies Program · 100 módulos · 2.183 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-2.183-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-100-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](../docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas por rol](../rutas/README.md) · [📖 Docs](../docs/README.md) · [🏛️ Fuentes](../docs/FUENTES-OFICIALES.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

```mermaid
flowchart LR
    CSV["curriculum/temario/*.md<br/>fuente de verdad"] --> B["scripts/construir.py"]
    RUT["data/rutas.json"] --> B
    B --> IDX["curriculum/INDEX.md"]
    B --> MOD["curriculum/modulos/*.md"]
    B --> SVG["assets/*.svg"]
    B --> RR["docs/RUTAS_DE_APRENDIZAJE.md y rutas/README.md"]
    B --> HDR["cabeceras de los .md"]
    CSV --> V["scripts/validar.py"]
    V --> CI["GitHub Actions"]
    MOD --> W["web/preparar.py → MkDocs → GitHub Pages"]
```

## Carpetas

| Carpeta | Contenido | Licencia |
|---|---|---|
| `curriculum/` | Temario por bloque (fuente), plan generado en CSV y Markdown, índice y un README por módulo | CC BY-NC-SA |
| `docs/` | Guías, método, ética, fuentes y estándares | CC BY-NC-SA |
| `rutas/` | Una guía por rol (índice y matriz generados; guías redactadas) | CC BY-NC-SA |
| `cases/`, `labs/`, `paths/`, `assessments/`, `sources/` | Casos, laboratorios, evaluación y fuentes | CC BY-NC-SA |
| `templates/` | Fichas y plantillas reutilizables | MIT |
| `agents/` | Perfiles de IA de apoyo (solo texto) | MIT |
| `data/` | Glosarios (`data/glosario/*.json`), roles y rutas | CC BY-NC-SA |
| `assets/` | Gráficos SVG generados | CC BY-NC-SA |
| `scripts/`, `tests/`, `web/`, `run.py`, `.github/` | Herramientas y CI | MIT |

## Principio

**El temario (`curriculum/temario/`) es la fuente de verdad.** El plan, los índices, los README de módulo, las figuras, el resumen de rutas, el índice de `rutas/` y los tres glosarios (desde `data/glosario/`) se **generan**; las guías de cada rol (`rutas/<rol>.md`) se redactan y se validan.

<!-- pie:inicio -->
---

<div align="center">

**Fuente oficial · vigencia · jurisdicción · contraargumento · trazabilidad**

**[Inicio](../README.md)** · **[Índice](../curriculum/INDEX.md)** · **[Rutas por rol](../rutas/README.md)** ·
**[Glosario](../docs/GLOSARIO.md)** · **[Fuentes](../docs/FUENTES-OFICIALES.md)** · **[Reuniones](../docs/GESTION_DE_REUNIONES.md)** · **[Roadmap](../ROADMAP.md)** ·
**[Cambios](../CHANGELOG.md)** · **[Contribuir](../CONTRIBUTING.md)** · **[Seguridad](../SECURITY.md)** ·
**[Soporte](../SUPPORT.md)** · **[Licencias](../LICENSING_AUDIT.md)**

<br>

**¿Te resulta útil? ⭐ Dale una estrella al repo.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/integral-legal-studies-program?style=social)](https://github.com/vladimiracunadev-create/integral-legal-studies-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/integral-legal-studies-program?style=social)](https://github.com/vladimiracunadev-create/integral-legal-studies-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

<sub>Material de estudio: no sustituye carrera, habilitación ni asesoría jurídica.</sub>

Hecho con ⚖️ y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
