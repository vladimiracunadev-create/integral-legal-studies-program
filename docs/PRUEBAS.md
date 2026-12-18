<!-- cabecera:inicio -->
<div align="center">

# 🧪 Pruebas

**Integral Legal Studies Program · 83 módulos · 1.362 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-1.362-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-83-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](../docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas](../docs/RUTAS_DE_APRENDIZAJE.md) · [📖 Docs](../docs/README.md) · [🏛️ Fuentes](../docs/FUENTES-OFICIALES.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

```bash
python -m unittest discover -s tests -v
```

| Archivo | Qué prueba |
|---|---|
| `tests/test_plan.py` | Integridad del plan: numeración continua, 3 clases de cierre por módulo, prerrequisitos válidos |
| `tests/test_datos.py` | Roles, rutas, glosario y manifest |
| `tests/test_enlaces.py` | Enlaces relativos de los `.md` |
| `tests/test_figuras.py` | SVG bien formados y uno por módulo |
| `tests/test_web.py` | Conversión de enlaces y alertas para MkDocs |

CI las ejecuta en Python 3.11, 3.12 y 3.13 ([workflow](../.github/workflows/test.yml)).

<!-- pie:inicio -->

---

<div align="center">

[⬆️ Volver arriba](#) · [🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas](../docs/RUTAS_DE_APRENDIZAJE.md) · [🤝 Contribuir](../CONTRIBUTING.md) · [📜 Licencias](../LICENSE-CONTENT.md)

**Integral Legal Studies Program** · © 2026 Vladimir Acuña · Contenido CC BY-NC-SA 4.0 · Código MIT

<sub>Material de estudio: no sustituye carrera, habilitación ni asesoría jurídica.</sub>

</div>
<!-- pie:fin -->
