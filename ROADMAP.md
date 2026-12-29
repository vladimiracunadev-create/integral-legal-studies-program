<!-- cabecera:inicio -->
<div align="center">

# 🗺️ Roadmap

**Integral Legal Studies Program · 100 módulos · 2.183 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-2.183-1d4ed8?style=flat-square)](curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-100-7c3aed?style=flat-square)](curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) · [📋 Clases](curriculum/INDEX.md) · [🧭 Rutas por rol](rutas/README.md) · [📖 Docs](docs/README.md) · [🏛️ Fuentes](docs/FUENTES-OFICIALES.md) · [❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

[← README principal](README.md) · [Changelog](CHANGELOG.md) · [Contribuir](CONTRIBUTING.md)

Integral Legal Studies Program tiene hoy el **temario completo** (bloques, módulos y clases) y su infraestructura. Falta lo más valioso y lo más lento: **escribir cada clase con fuente oficial verificada**. Este roadmap ordena ese trabajo sin prometer fechas. Las cifras vigentes están en el [índice](curriculum/INDEX.md) y se obtienen con `python run.py resumen`.

## Estados de una clase

| Estado | Significado |
|---|---|
| `planificada` | Existe en el temario con título; aún no tiene texto |
| `borrador` | Tiene texto, pero faltan fuentes o verificación de vigencia |
| `verificada` | Cumple los 26 puntos del [contrato](docs/ESTANDAR_CLASE_PROFUNDA.md) y sus fuentes se revisaron |
| `vigente` | Verificada y con fecha de última actualización dentro de su ciclo |

Hoy las 596 clases de los bloques [A](curriculum/bloques/A/README.md), [B](curriculum/bloques/B/README.md) y [C](curriculum/bloques/C/README.md) están en `borrador` (redactadas con apoyo de IA, sin revisión experta); las demás están `planificadas`, incluidas las 33 del [módulo 03, Derecho romano](curriculum/modulos/modulo-03.md), que son las siguientes en redactarse, y las de la [ampliación curricular](docs/MIGRACION_AMPLIACION.md).

## Cómo evoluciona el temario

El temario no es definitivo. Se espera **agregar, dividir, fusionar o reordenar módulos** a medida que se redacten las clases y se contraste con la práctica y con quienes enseñen con él. Cada cambio se hace en [`curriculum/temario/`](curriculum/temario/) y se documenta en el [CHANGELOG](CHANGELOG.md).

## Fases

### Fase 0 — Plan e infraestructura ✅
Temario, licencias, guías, plantillas, rutas, validación, sitio, CI y visuales.

### Fase 1 — Fundamentos y método (bloque A)
Base de todas las rutas; no depende de cambios legislativos frecuentes.

### Fase 2 — Derecho público y privado troncal (bloques B y C)

### Fase 3 — Penal, investigación y forense (bloque D)

### Fase 4 — Laboral, empresa, finanzas y sectores (bloques E y F)

### Fase 5 — Internacional, comparado y práctica (bloques G y H)

### Transversal
- Glosarios: revisión por personas expertas de las definiciones de `data/glosario/` y ampliación continua del vocabulario forense.
- Casos: banco de casos ficticios rotulados y casos maestros evolutivos.
- Laboratorios: guion, datos sintéticos y rúbrica de cada uno de los 20.
- Autoevaluaciones por módulo.
- Control de vigencia: revisión periódica de normas citadas.

## Fuera de alcance

Asesoría sobre casos reales, representación judicial, sustitución de la carrera o de la habilitación profesional.

<!-- pie:inicio -->
---

<div align="center">

**Fuente oficial · vigencia · jurisdicción · contraargumento · trazabilidad**

**[Inicio](README.md)** · **[Índice](curriculum/INDEX.md)** · **[Rutas por rol](rutas/README.md)** ·
**[Glosario](docs/GLOSARIO.md)** · **[Fuentes](docs/FUENTES-OFICIALES.md)** · **[Reuniones](docs/GESTION_DE_REUNIONES.md)** · **[Roadmap](ROADMAP.md)** ·
**[Cambios](CHANGELOG.md)** · **[Contribuir](CONTRIBUTING.md)** · **[Seguridad](SECURITY.md)** ·
**[Soporte](SUPPORT.md)** · **[Licencias](LICENSING_AUDIT.md)**

<br>

**¿Te resulta útil? ⭐ Dale una estrella al repo.**

[![GitHub stars](https://img.shields.io/github/stars/vladimiracunadev-create/integral-legal-studies-program?style=social)](https://github.com/vladimiracunadev-create/integral-legal-studies-program/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/vladimiracunadev-create/integral-legal-studies-program?style=social)](https://github.com/vladimiracunadev-create/integral-legal-studies-program/network/members)
[![Follow](https://img.shields.io/github/followers/vladimiracunadev-create?style=social&label=Follow)](https://github.com/vladimiracunadev-create)

<sub>Material de estudio: no sustituye carrera, habilitación ni asesoría jurídica.</sub>

Hecho con ⚖️ y ☕ por [Vladimir Acuña](https://github.com/vladimiracunadev-create)

</div>
<!-- pie:fin -->
