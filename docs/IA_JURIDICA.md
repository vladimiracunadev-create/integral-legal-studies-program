<!-- cabecera:inicio -->
<div align="center">

# 🤖 IA jurídica

**Integral Legal Studies Program · 100 módulos · 2.183 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-2.183-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-100-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](../docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas por rol](../rutas/README.md) · [📖 Docs](../docs/README.md) · [🏛️ Fuentes](../docs/FUENTES-OFICIALES.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

> **La IA nunca es fuente.** Puede inventar artículos, fallos, plazos y citas con total seguridad aparente.

## Qué sí

| Uso | Ejemplo | Control humano |
|---|---|---|
| Explorar | Mapear un tema antes de leer | Contrastar con fuente primaria |
| Clasificar | Ordenar documentos por tipo | Revisar una muestra |
| Extraer | Sacar fechas y partes de un texto | Verificar contra el original |
| Comparar | Diferencias entre dos versiones de una norma | Revisar en Ley Chile |
| Cronologías | Ordenar hechos de un expediente ficticio | Cotejar con cada documento |
| Hipótesis | Proponer teorías rivales | Evaluar con prueba |
| Revisión | Detectar inconsistencias en un escrito | Decidir tú |

## Qué no

- Citar normas o fallos “de memoria”.
- Afirmar vigencia, competencia o plazos sin verificar.
- Procesar datos de clientes o información reservada en servicios externos.
- Redactar escritos para tribunales sin revisión de profesional habilitado.

## Verificación obligatoria

Antes de usar cualquier salida de IA, verifica **artículos, vigencia, fallos, citas, plazos, competencia y hechos**.

## Confidencialidad

Protege secreto profesional, confidencialidad y datos: **minimiza** la información, anonimiza, y **registra la procedencia** de cada dato y de cada salida.

## Ejercicios de detección

Cada módulo incluye una trampa donde la IA alucina autoridad. Señales típicas:

| Señal | Qué hacer |
|---|---|
| Rol o número de ley que “suena bien” | Búscalo en la fuente oficial; si no existe, descártalo |
| Cita textual sin enlace | Ubica el original y compara palabra por palabra |
| Plazo expresado con total seguridad | Confírmalo en el texto vigente |
| Mezcla de ordenamientos | Fija la jurisdicción y rehaz la búsqueda |

## Declaración de uso

Todo trabajo declara: herramienta, para qué se usó, qué se verificó y dónde. Plantilla en [templates/DECLARACION_USO_IA.md](../templates/DECLARACION_USO_IA.md).

Ver también [PROMPT-MAESTRO](../PROMPT-MAESTRO.md) y los perfiles de [agents/](../agents/README.md).

## Agentes y skills propuestos para audiencias y reuniones

> [!NOTE]
> Estado de todos: `propuesto`. **No se implementan ahora.** Son perfiles de texto, no programas que se ejecuten.

**Principio:** ninguna herramienta sustituye decisiones que corresponden a profesionales habilitados o a autoridades. Todo agente apoya el estudio y la preparación; la decisión y la responsabilidad son humanas.

Reglas comunes a todos los perfiles:

- **Verificación de fuentes:** toda norma, fallo o cita se contrasta en fuente oficial ([fuentes oficiales](FUENTES-OFICIALES.md)); lo no verificado se marca `PENDIENTE DE VERIFICAR`.
- **Revisión humana:** una persona revisa y firma lo que se use.
- **Citación:** jurisdicción, número, publicación, vigencia y fecha de consulta (normas); tribunal, rol y fecha (sentencias).
- **Protección de datos:** solo datos ficticios o anonimizados; nunca información de clientes.
- **Prevención de alucinaciones:** no completa vacíos con datos que «suenan bien»; pregunta o declara el límite.

| Agente | Función | Límites | Estado |
|---|---|---|---|
| Investigación jurídica | Proponer una ruta de búsqueda, fuentes y términos | No afirma el contenido de una norma ni de un fallo; solo orienta dónde buscar | `propuesto` |
| Análisis documental | Clasificar, extraer fechas, partes y cronologías de documentos ficticios | No interpreta su valor probatorio ni sustituye la lectura del original | `propuesto` |
| Preparación de audiencias | Armar listas de preparación, guiones de práctica y preguntas de repaso | No redacta ni sugiere declaraciones de testigos; no induce respuestas | `propuesto` |
| Revisión de normativa | Preparar el control de vigencia, modificaciones y derogaciones | No afirma vigencia; entrega lista de verificación | `propuesto` |
| Simulación jurídica | Encarnar un rol (contraparte, juez, testigo) en ejercicios rotulados FICTICIO | No es un tribunal ni una parte real; no emite resoluciones con valor | `propuesto` |
| Estrategia procesal | Plantear hipótesis, riesgos y alternativas de un caso ficticio | No recomienda una conducta en un caso real ni garantiza resultados | `propuesto` |
| Negociación | Practicar intereses, alternativas y propuestas con roles | No decide por las partes ni pacta en su nombre | `propuesto` |
| Revisión de jurisprudencia | Organizar fichas y detectar fallos contradictorios para su lectura | No cita fallos de memoria; solo trabaja con fichas verificadas | `propuesto` |
| Control curricular | Revisar numeración de módulos, enlaces, rótulos FICTICIO y coherencia | No modifica contenido sin revisión; no agrega normas | `propuesto` |

Cada perfil, si se llega a implementar, vivirá en [agents/](../agents/README.md) y exigirá la [declaración de uso de IA](../templates/DECLARACION_USO_IA.md).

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
