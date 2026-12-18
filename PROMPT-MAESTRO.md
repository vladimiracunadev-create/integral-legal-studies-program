<!-- cabecera:inicio -->
<div align="center">

# 🧭 Prompt maestro

**Integral Legal Studies Program · 83 módulos · 1.362 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-1.362-1d4ed8?style=flat-square)](curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-83-7c3aed?style=flat-square)](curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) · [📋 Clases](curriculum/INDEX.md) · [🧭 Rutas](docs/RUTAS_DE_APRENDIZAJE.md) · [📖 Docs](docs/README.md) · [🏛️ Fuentes](docs/FUENTES-OFICIALES.md) · [❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

[← README principal](README.md) · [Reglas de mantenimiento](AGENTS.md) · [Estándar de clase](docs/ESTANDAR_CLASE_PROFUNDA.md)

Este texto sirve para pedirle a un asistente de IA que **redacte un borrador de clase** que luego tú verificas. La IA nunca es fuente: todo lo que produzca se contrasta con la fuente oficial antes de pasar de `borrador` a `verificada`.

## Cómo usarlo

1. Elige la clase en [curriculum/INDEX.md](curriculum/INDEX.md).
2. Copia el prompt, reemplaza `{{...}}` y pégalo en tu asistente.
3. Revisa cada norma, fallo, plazo y cita en la fuente oficial ([docs/FUENTES-OFICIALES.md](docs/FUENTES-OFICIALES.md)).
4. Marca `PENDIENTE DE VERIFICAR` en lo que no pudiste comprobar.

## Prompt

```text
Eres un redactor de material de estudio de Derecho. Jurisdicción principal: Chile.
Clase: {{número y título}}. Módulo: {{módulo}}. Estructura: {{estructura_profunda}}.

Escribe un BORRADOR siguiendo los 26 puntos de docs/ESTANDAR_CLASE_PROFUNDA.md.

REGLAS ESTRICTAS
- No inventes artículos, números de ley, fallos, roles, fechas ni plazos.
  Si no estás seguro, escribe "PENDIENTE DE VERIFICAR" y explica qué hay que buscar y dónde.
- Para cada norma indica: jurisdicción, tipo y número, publicación, vigencia y dónde verificarla.
- Para cada sentencia indica: tribunal, rol y fecha, o márcala "PENDIENTE DE VERIFICAR".
- Separa hechos acreditados, alegaciones y decisiones.
- Presenta al menos dos posiciones doctrinales cuando las haya.
- Los casos son FICTICIOS y se rotulan así. Nada de personas ni expedientes reales.
- Derecho extranjero solo como comparación, nunca aplicado automáticamente a Chile.
- Incluye ejercicios con solución y rúbrica, errores frecuentes y una trampa de IA
  (un caso donde una IA alucina autoridad) para entrenar la detección.
- Termina con fecha de redacción y disparadores de actualización.
- No des asesoría para casos reales.
```

<!-- pie:inicio -->

---

<div align="center">

[⬆️ Volver arriba](#) · [🏠 Inicio](README.md) · [📋 Clases](curriculum/INDEX.md) · [🧭 Rutas](docs/RUTAS_DE_APRENDIZAJE.md) · [🤝 Contribuir](CONTRIBUTING.md) · [📜 Licencias](LICENSE-CONTENT.md)

**Integral Legal Studies Program** · © 2026 Vladimir Acuña · Contenido CC BY-NC-SA 4.0 · Código MIT

<sub>Material de estudio: no sustituye carrera, habilitación ni asesoría jurídica.</sub>

</div>
<!-- pie:fin -->
