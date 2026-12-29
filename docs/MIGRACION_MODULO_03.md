<!-- cabecera:inicio -->
<div align="center">

# MIGRACION_MODULO_03

**Integral Legal Studies Program · 100 módulos · 2.183 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-2.183-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-100-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](../docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas por rol](../rutas/README.md) · [📖 Docs](../docs/README.md) · [🏛️ Fuentes](../docs/FUENTES-OFICIALES.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

Informe de aceptación de la inserción del [módulo 03, Derecho romano](../curriculum/modulos/modulo-03.md).

- Commit de origen: `ee6e00c` (para recuperar el estado anterior: `git checkout ee6e00c`).
- Procedimiento: [`scripts/migrar_numeracion.py`](../scripts/migrar_numeracion.py). Sin argumentos simula; con `--aplicar` ejecuta; si el manifiesto ya existe no vuelve a desplazar.
- Equivalencias clase por clase: [manifiesto](../data/migraciones/2026-12-29-insercion-modulo-03.json), con identificador anterior y nuevo, título, rutas, estado y verificación.

## Inventario antes y después

| Elemento | Antes | Después |
|---|---:|---:|
| Bloques | 9 | 9 |
| Módulos | 95 | 96 |
| Clases | 2.026 | 2.059 |
| Módulos del bloque A | 8 | 9 |
| Clases del bloque A | 122 | 155 |
| Clases redactadas | 596 | 596 |
| Rutas por rol | 47 | 48 |

## Integridad

| Comprobación | Resultado |
|---|---|
| Clases del inventario anterior con identificador nuevo | 2026 |
| Clases conservadas (texto igual salvo cifras de referencia) | 2026 |
| Clases por revisar | 0 |
| Archivos movidos | 3266 |
| Destinos repetidos o sobrescritos | 0 |

La verificación compara cada clase redactada antes y después con las cifras neutralizadas: cambian solo números, nunca redacción. Qué número sube lo deciden reglas explícitas del script.

## Qué no se tocó

- Puntajes de rúbricas y rangos de artículos con forma parecida a un código de clase.
- Versión, licencias, autoría e identidad. No se creó ningún release.
- El texto de las entradas anteriores del CHANGELOG: solo se reapuntaron sus enlaces.

## Límites

- Las 33 clases del módulo 03 no están redactadas.
- Un enlace externo que apunte a una ruta antigua (`modulo-03.md` o `clases/03/`) llegará a otra materia o a ninguna: la equivalencia se consulta en el manifiesto.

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
