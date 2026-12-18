<!-- cabecera:inicio -->
<div align="center">

# 🛠️ Cómo contribuir

**Integral Legal Studies Program · 83 módulos · 1.362 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-1.362-1d4ed8?style=flat-square)](curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-83-7c3aed?style=flat-square)](curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) · [📋 Clases](curriculum/INDEX.md) · [🧭 Rutas](docs/RUTAS_DE_APRENDIZAJE.md) · [📖 Docs](docs/README.md) · [🏛️ Fuentes](docs/FUENTES-OFICIALES.md) · [❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

[← README principal](README.md) · [Código de conducta](CODE_OF_CONDUCT.md) · [Estándar de clase](docs/ESTANDAR_CLASE_PROFUNDA.md) · [Roadmap](ROADMAP.md)

Gracias por querer mejorar Integral Legal Studies Program. Hay tres maneras de ayudar, de menor a mayor esfuerzo.

## 1. Reportar un error o una fuente desactualizada

Abre un [issue](https://github.com/vladimiracunadev-create/integral-legal-studies-program/issues/new/choose) con la plantilla correspondiente. Un buen reporte incluye:

- el archivo y la clase afectada;
- qué dice y qué debería decir;
- la **fuente oficial** que lo respalda, con fecha de consulta.

## 2. Mejorar un documento existente

1. Haz un fork y una rama: `git checkout -b mejora/<tema>`.
2. Cambia solo lo necesario. Conserva identificadores y numeración de clases.
3. Ejecuta las comprobaciones:

   ```bash
   python run.py validar
   python -m unittest discover -s tests -v
   ```

4. Abre el pull request con la plantilla. Describe qué cambiaste y qué fuente lo respalda.

## 3. Escribir una clase

Una clase **no es una lista ni un resumen**. Debe cumplir el [contrato de profundidad](docs/ESTANDAR_CLASE_PROFUNDA.md) y partir de [templates/CLASE.md](templates/CLASE.md).

## Reglas que no se negocian

| Regla | Por qué |
|---|---|
| Fuente oficial y vigencia verificadas | Una norma derogada enseña mal |
| Jurisdicción explícita | Derecho extranjero no se aplica solo a Chile |
| La IA nunca es fuente | Puede inventar artículos y fallos |
| No inventar artículos, fallos ni plazos | Si no puedes verificarlo, escribe `PENDIENTE DE VERIFICAR` |
| Casos ficticios, rotulados | Evita confundirlos con jurisprudencia |
| Separar hechos acreditados, alegaciones y decisiones | Es la base del razonamiento jurídico |

## Estilo

Español claro, frases cortas, términos técnicos definidos al primer uso. Un archivo, una idea. Markdown validado por `markdownlint` (ver [.markdownlint-cli2.jsonc](.markdownlint-cli2.jsonc)).

## Licencia de las contribuciones

Al contribuir aceptas que tu aporte se publique bajo la licencia que corresponda a su carpeta: MIT para código y plantillas, CC BY-NC-SA 4.0 para contenido ([LICENSE-CONTENT.md](LICENSE-CONTENT.md)).

<!-- pie:inicio -->

---

<div align="center">

[⬆️ Volver arriba](#) · [🏠 Inicio](README.md) · [📋 Clases](curriculum/INDEX.md) · [🧭 Rutas](docs/RUTAS_DE_APRENDIZAJE.md) · [🤝 Contribuir](CONTRIBUTING.md) · [📜 Licencias](LICENSE-CONTENT.md)

**Integral Legal Studies Program** · © 2026 Vladimir Acuña · Contenido CC BY-NC-SA 4.0 · Código MIT

<sub>Material de estudio: no sustituye carrera, habilitación ni asesoría jurídica.</sub>

</div>
<!-- pie:fin -->
