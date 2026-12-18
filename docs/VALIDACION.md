<!-- cabecera:inicio -->
<div align="center">

# ✅ Validación

**Integral Legal Studies Program · 60 módulos · 1.200 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-1.200-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-60-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](../docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas](../docs/RUTAS_DE_APRENDIZAJE.md) · [📖 Docs](../docs/README.md) · [🏛️ Fuentes](../docs/FUENTES-OFICIALES.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

`python run.py validar` comprueba:

| Control | Regla |
|---|---|
| Plan | Exactamente 1.200 clases, numeradas 1 a 1.200 sin saltos |
| Módulos | 60 módulos, 20 clases cada uno, en orden |
| Estructura | Cada módulo usa las mismas 20 etapas, en el mismo orden |
| Manifest | Cifras de `manifest.json` coinciden con el CSV |
| Roles | Los 21 roles tienen competencias, límites, documentos y fuentes |
| Rutas | Todos los módulos citados en `data/rutas.json` existen |
| Glosario | Sin términos duplicados; estados válidos |
| Enlaces | Los enlaces relativos de todos los `.md` apuntan a archivos existentes |
| Generados | `curriculum/INDEX.md` y los README de módulo están al día |

## Validación pedagógica

Más allá de lo automático, antes de pasar una clase a `verificada`: revisión por una persona del área, prueba con estudiantes y contraste de cada fuente con su original. Ver [estándares de evidencia](ESTANDARES_DE_EVIDENCIA.md).
