<!-- cabecera:inicio -->
<div align="center">

# Ciclo de vida del caso jurídico

**Integral Legal Studies Program · 100 módulos · 2.183 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-2.183-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-100-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](../docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas por rol](../rutas/README.md) · [📖 Docs](../docs/README.md) · [🏛️ Fuentes](../docs/FUENTES-OFICIALES.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

> **Aviso.** Este documento ordena el camino de un caso en 28 etapas para estudiar y simular. No contiene normas, plazos ni cifras. Los procedimientos reales dependen de la materia, el tribunal y la ley vigente, que deben verificarse en fuentes oficiales. Las actuaciones de EE. UU. se incluyen solo como comparación y **no son aplicables en Chile**. La IA no es fuente. Los ejemplos son `FICTICIO`.

## Los casos no recorren todas las etapas

Un caso rara vez pasa por las 28 etapas. Muchos terminan en una consulta, en un acuerdo temprano, en una mediación o en una salida alternativa. Otros no llegan a juicio, o terminan con sentencia sin recursos. Las etapas son un mapa para ubicarse, no una secuencia obligatoria.

## Diagrama del camino principal y sus bifurcaciones

```mermaid
flowchart TD
    A[Aparición del conflicto] --> B[Consulta y admisión]
    B --> C[Conflictos de interés]
    C --> D[Antecedentes, investigación y evaluación]
    D --> E[Teoría del caso]
    E --> F{Salida temprana}
    F -->|Acuerdo temprano| Z[Cumplimiento y cierre]
    F -->|Mediación o conciliación| M[Acuerdo o fracaso]
    M -->|Acuerdo| Z
    M -->|Fracaso| G[Demanda, denuncia o querella]
    F -->|Litigar| G
    G --> H[Inicio del procedimiento]
    H --> I{Tipo de procedimiento}
    I -->|Salida alternativa| Z
    I -->|Terminación anticipada| S[Sentencia]
    I -->|Procedimiento especial| P[Pruebas y audiencias]
    I -->|Procedimiento general| P
    P --> J[Preparación y simulación]
    J --> K[Negociaciones finales]
    K -->|Acuerdo| Z
    K -->|Sin acuerdo| L[Juicio]
    L --> S
    S --> R{Recursos}
    R -->|Se interponen| T[Resolución de recursos]
    R -->|No se interponen| X[Ejecución]
    T --> X
    X --> Z
    Z --> V[Seguimiento y evaluación de resultados]
```

## Las 28 etapas

| N.º | Etapa | Qué ocurre | Actuaciones o reuniones típicas (Chile) | Equivalentes en EE. UU. | Módulos |
|:-:|---|---|---|---|---|
| 1 | Aparición del conflicto | Surge una controversia, un daño o una necesidad jurídica | Hecho que origina el conflicto; primeras conversaciones entre las partes | Notificación o demanda previa (*demand letter*) | [módulo 01](../curriculum/modulos/modulo-01.md), [módulo 32](../curriculum/modulos/modulo-32.md) |
| 2 | Consulta jurídica | La persona consulta a un abogado y expone su problema | Entrevista inicial | *Initial consultation* | [módulo 81](../curriculum/modulos/modulo-81.md), [módulo 83](../curriculum/modulos/modulo-83.md) |
| 3 | Admisión del cliente | Se decide aceptar el encargo y se pacta su alcance | Contrato de prestación de servicios; carta de encargo | *Engagement letter* | [módulo 82](../curriculum/modulos/modulo-82.md), [módulo 83](../curriculum/modulos/modulo-83.md) |
| 4 | Evaluación de conflictos de interés | Se verifica que no haya intereses incompatibles | Revisión interna de clientes y casos | *Conflict check* | [módulo 82](../curriculum/modulos/modulo-82.md), [módulo 81](../curriculum/modulos/modulo-81.md) |
| 5 | Recopilación de antecedentes | Se reúnen documentos y datos del cliente | Reunión con el cliente; solicitud de documentos | Reunión con el cliente | [módulo 83](../curriculum/modulos/modulo-83.md), [módulo 87](../curriculum/modulos/modulo-87.md) |
| 6 | Investigación | Se investigan hechos y fuentes | Averiguaciones, peticiones de información, revisión de registros | Investigación de hechos previa a la demanda | [módulo 08](../curriculum/modulos/modulo-08.md), [módulo 40](../curriculum/modulos/modulo-40.md), [módulo 46](../curriculum/modulos/modulo-46.md) |
| 7 | Evaluación normativa | Se identifican normas aplicables y su vigencia | Estudio de fuentes y jurisprudencia | Investigación jurídica (*legal research*) | [módulo 08](../curriculum/modulos/modulo-08.md), [módulo 09](../curriculum/modulos/modulo-09.md) |
| 8 | Evaluación de riesgos | Se estiman riesgos, costos y escenarios | Informe o memorándum al cliente | *Case assessment* | [módulo 83](../curriculum/modulos/modulo-83.md), [módulo 96](../curriculum/modulos/modulo-96.md), [módulo 98](../curriculum/modulos/modulo-98.md) |
| 9 | Teoría del caso | Se articulan hechos, derecho y prueba en una narración coherente | Sesión de estrategia | *Case theory* | [módulo 80](../curriculum/modulos/modulo-80.md), [módulo 38](../curriculum/modulos/modulo-38.md) |
| 10 | Negociación preliminar | Se explora un acuerdo antes de litigar | Reuniones o intercambio de propuestas con la contraparte | *Pre-suit settlement negotiation* | [módulo 32](../curriculum/modulos/modulo-32.md), [módulo 100](../curriculum/modulos/modulo-100.md) |
| 11 | Mediación o conciliación | Un tercero facilita un acuerdo | Sesiones de mediación; audiencia de conciliación judicial | *Mediation*, *settlement conference* | [módulo 32](../curriculum/modulos/modulo-32.md) |
| 12 | Preparación de la demanda, denuncia o querella | Se redacta el escrito que inicia el caso | Redacción y revisión con el cliente | *Complaint*, denuncia o acusación según el caso | [módulo 78](../curriculum/modulos/modulo-78.md), [módulo 30](../curriculum/modulos/modulo-30.md), [módulo 39](../curriculum/modulos/modulo-39.md) |
| 13 | Inicio del procedimiento | Se presenta el escrito y se notifica | Presentación, tramitación y notificación | *Filing* y *service of process* | [módulo 30](../curriculum/modulos/modulo-30.md), [módulo 37](../curriculum/modulos/modulo-37.md), [módulo 84](../curriculum/modulos/modulo-84.md) |
| 14 | Contestación y excepciones | La contraparte responde y puede oponer defensas | Contestación, excepciones, reconvención | *Answer* y *motion to dismiss* | [módulo 30](../curriculum/modulos/modulo-30.md), [módulo 31](../curriculum/modulos/modulo-31.md) |
| 15 | Obtención de pruebas | Se reúnen y aportan pruebas | Peticiones de prueba, peritajes, diligencias | *Discovery*, incluida la *deposition* | [módulo 80](../curriculum/modulos/modulo-80.md), [módulo 41](../curriculum/modulos/modulo-41.md), [módulo 42](../curriculum/modulos/modulo-42.md) |
| 16 | Audiencias preliminares | Se resuelven cuestiones previas al juicio | Audiencia de control o de preparación; audiencia preparatoria (PENDIENTE DE VERIFICAR su denominación según la reforma procesal civil) | *Pretrial conference* | [módulo 37](../curriculum/modulos/modulo-37.md), [módulo 30](../curriculum/modulos/modulo-30.md) |
| 17 | Preparación del juicio | Se organiza la prueba, el orden y los argumentos | Reuniones de equipo; plan de juicio | *Trial preparation* | [módulo 38](../curriculum/modulos/modulo-38.md), [módulo 79](../curriculum/modulos/modulo-79.md) |
| 18 | Preparación legítima de testigos | Se orienta a los testigos sobre el procedimiento | Reunión informativa con el testigo | *Witness preparation* | [módulo 79](../curriculum/modulos/modulo-79.md), [módulo 82](../curriculum/modulos/modulo-82.md) |
| 19 | Simulación judicial | Se ensaya el juicio o la audiencia | Ensayo de alegatos e interrogatorios | *Mock trial* | [módulo 79](../curriculum/modulos/modulo-79.md), [módulo 87](../curriculum/modulos/modulo-87.md), [módulo 88](../curriculum/modulos/modulo-88.md) |
| 20 | Negociaciones finales | Se busca un acuerdo antes del fallo | Conversaciones previas al juicio o en el curso de este | *Plea negotiation* o *settlement* | [módulo 32](../curriculum/modulos/modulo-32.md), [módulo 38](../curriculum/modulos/modulo-38.md) |
| 21 | Juicio | Se presenta la prueba y se argumenta | Audiencia de juicio oral o audiencia de prueba | *Trial* | [módulo 38](../curriculum/modulos/modulo-38.md), [módulo 79](../curriculum/modulos/modulo-79.md) |
| 22 | Sentencia | El tribunal resuelve | Lectura y notificación de la sentencia | *Verdict* y *judgment* | [módulo 30](../curriculum/modulos/modulo-30.md), [módulo 38](../curriculum/modulos/modulo-38.md) |
| 23 | Recursos | Se impugna la decisión | Interposición de recursos y alegatos ante el tribunal superior | *Appeal* | [módulo 31](../curriculum/modulos/modulo-31.md), [módulo 88](../curriculum/modulos/modulo-88.md) |
| 24 | Ejecución | Se hace efectiva la decisión | Cumplimiento forzado, medidas de apremio | *Enforcement of judgment* | [módulo 31](../curriculum/modulos/modulo-31.md), [módulo 55](../curriculum/modulos/modulo-55.md) |
| 25 | Cumplimiento | Se verifica el cumplimiento voluntario o forzado | Pago, entrega o ejecución de lo ordenado | Cumplimiento (*compliance*) | [módulo 31](../curriculum/modulos/modulo-31.md), [módulo 47](../curriculum/modulos/modulo-47.md) |
| 26 | Seguimiento | Se vigila lo cumplido y lo pendiente | Reuniones con el cliente y verificaciones | *Post-judgment monitoring* | [módulo 83](../curriculum/modulos/modulo-83.md), [módulo 88](../curriculum/modulos/modulo-88.md) |
| 27 | Cierre del caso | Se cierra el expediente y se informa al cliente | Informe final; devolución de documentos; archivo | *Case closing* | [módulo 83](../curriculum/modulos/modulo-83.md), [módulo 82](../curriculum/modulos/modulo-82.md) |
| 28 | Evaluación de resultados | Se analiza lo aprendido y el resultado | Revisión interna; retroalimentación | *Post-mortem* | [módulo 83](../curriculum/modulos/modulo-83.md), [módulo 87](../curriculum/modulos/modulo-87.md), [módulo 88](../curriculum/modulos/modulo-88.md) |

Las equivalencias de EE. UU. son aproximadas: ver [matriz comparada](MATRIZ_COMPARADA.md). Si no se conoce una equivalencia con certeza, debe indicarse `PENDIENTE DE VERIFICAR`.

## Preparar legítimamente a un testigo e inducir o fabricar su declaración

| Preparar legítimamente | Inducir o fabricar (inaceptable) |
|---|---|
| Explicar cómo es la audiencia, quién participa y qué se espera | Decirle qué debe responder aunque no sea verdad |
| Recordarle que debe decir lo que sabe y recuerda | Sugerirle recuerdos que no tiene |
| Practicar la forma de responder con claridad | Ensayar respuestas falsas o evasivas |
| Revisar con él sus propios dichos o documentos | Entregarle una versión elaborada por el abogado |
| Informarle que puede decir «no sé» o «no recuerdo» | Presionarlo para que modifique su relato |

Fabricar o inducir una declaración falsa puede comprometer la responsabilidad profesional y penal del abogado. El abogado no debe presentar prueba que sabe falsa. El detalle normativo y deontológico se estudia en [módulo 82](../curriculum/modulos/modulo-82.md) y en [módulo 79](../curriculum/modulos/modulo-79.md); consúltese la fuente oficial vigente.

Ejemplo `FICTICIO`: una testigo duda sobre la hora de un hecho. El abogado le dice que responda lo que realmente recuerda y que, si no lo recuerda, lo diga. Eso es preparación legítima. Sería inducción si le dijera que «diga que fue de noche porque nos conviene».

## Confidencialidad

- El abogado debe proteger la información que recibe del cliente. El alcance y las excepciones deben verificarse en las normas y códigos profesionales vigentes: PENDIENTE DE VERIFICAR.
- La confidencialidad rige desde la consulta, aunque el cliente no contrate.
- En una mediación o negociación, lo que se diga puede tener un régimen especial de reserva: PENDIENTE DE VERIFICAR según la materia.
- Los datos personales y los documentos se protegen durante todo el ciclo y tras el cierre, incluido el uso de herramientas digitales y de IA.
- Los casos de práctica deben usar datos `FICTICIO`.

Se estudia en [módulo 82](../curriculum/modulos/modulo-82.md), [módulo 83](../curriculum/modulos/modulo-83.md), [módulo 18](../curriculum/modulos/modulo-18.md) y [módulo 85](../curriculum/modulos/modulo-85.md).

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
