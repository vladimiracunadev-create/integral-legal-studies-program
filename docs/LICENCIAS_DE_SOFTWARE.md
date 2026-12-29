<!-- cabecera:inicio -->
<div align="center">

# 🧾 Licencias de software y sus documentos

**Integral Legal Studies Program · 100 módulos · 2.183 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-2.183-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-100-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](../docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas por rol](../rutas/README.md) · [📖 Docs](../docs/README.md) · [🏛️ Fuentes](../docs/FUENTES-OFICIALES.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

[← Docs](README.md) · [Módulo 67](../curriculum/modulos/modulo-67.md) · [Guía del bloque F](../curriculum/bloques/F/README.md) · [🏠 README principal](../README.md)

Guía de estudio para leer y redactar los documentos que acompañan a un programa computacional. Las clases están en el [módulo 67](../curriculum/modulos/modulo-67.md). **No es asesoría ni un modelo listo para firmar.** Los ejemplos son **FICTICIOS**.

## La norma leída

| Dato | Detalle |
|---|---|
| Jurisdicción | Chile |
| Norma | Ley 17.336, sobre propiedad intelectual |
| Publicación | 2 de octubre de 1970 |
| Versión consultada | Última versión, 3 de noviembre de 2017 (modificada por la Ley 21.045) |
| Fecha de consulta | 24 de diciembre de 2026 |
| Fuente | <https://www.bcn.cl/leychile/navegar?idNorma=28933> |

| Punto | Artículo | Qué dice, resumido |
|---|---|---|
| Qué se protege | 3, n.º 16 | Los programas computacionales, como programa fuente u objeto, con su documentación preparatoria, descripción técnica y manuales de uso. |
| Programas hechos por dependientes | 8 | El titular es quien emplea a las personas que lo produjeron en sus funciones laborales, salvo estipulación escrita en contrario. |
| Programas por encargo | 8 | Los derechos del autor se reputan cedidos a quien encargó, salvo estipulación escrita en contrario. |
| Autorización de uso | 20 | Es el permiso del titular en cualquier forma contractual; debe precisar derechos, plazo, remuneración y forma de pago, ejemplares, territorio y límites. A la persona autorizada no se le reconocen derechos mayores que los que figuren, salvo los inherentes. |
| Arrendamiento comercial | 37 bis | El autor puede autorizarlo o prohibirlo, salvo que el programa no sea el objeto esencial del arriendo. |
| Usos sin autorización | 71 Ñ | Copia o adaptación esencial para el uso, o de respaldo; ingeniería inversa para compatibilidad o investigación y desarrollo; pruebas, corrección y seguridad, todo sobre copia legítima y con límites. |
| Infracciones | 79 | Utilizar sin facultad una obra protegida, o cobrar u otorgar licencias sin autorización, es falta o delito según el caso. |

> El resumen no reemplaza el texto. Antes de usar un artículo, léelo completo en Ley Chile y comprueba que siga vigente.

## Los documentos

| Documento | Para qué sirve | Qué revisar |
|---|---|---|
| Licencia de software | Autorizar usos del programa | Derechos concedidos, plazo, territorio, precio, número de usuarios o copias, límites |
| Acuerdo de usuario final (EULA) | Condiciones que acepta quien usa | Cómo se acepta y queda probado; cláusulas de adhesión; cambios posteriores |
| Cesión de derechos | Transferir derechos patrimoniales | Qué derechos, sobre qué versiones, precio, constancia escrita |
| Contrato de trabajo o de prestación con cláusula de propiedad intelectual | Fijar de quién es lo que se crea | Alcance, obras previas, herramientas propias, excepciones pactadas |
| Contrato de desarrollo | Encargar un programa | Entregables, aceptación, titularidad, componentes de terceros, garantía |
| Software como servicio y nivel de servicio | Usar un programa alojado por el proveedor | Disponibilidad, datos, seguridad, salida y devolución de la información |
| Depósito de código fuente | Proteger la continuidad | Qué se deposita, quién custodia, cuándo se libera |
| Acuerdo de contribución | Recibir aportes a un proyecto | Cesión o licencia del aporte, declaración de autoría |
| Licencia de código abierto | Distribuir con condiciones abiertas | Avisos que conservar, obligaciones al redistribuir, patentes, compatibilidad |
| Acuerdo de confidencialidad | Proteger código y secretos | Qué es confidencial, duración, excepciones |

## Crear una licencia propia y presentarla

Antes de escribir una licencia nueva, conviene usar una existente: la compatibilidad y la confianza se ganan con licencias conocidas. Publicar el texto en un repositorio público la da a conocer, pero **no la aprueba ni la registra**.

| | Lista de licencias SPDX | Open Source Initiative (OSI) |
|---|---|---|
| Qué se obtiene | Un identificador corto en la lista | Aprobación como licencia de código abierto |
| Cómo se pide | Formulario en línea (vía preferida), plantilla de incidencia o lista de correo | Envío a la lista de correo `license-review`, con revisión pública |
| Quién revisa | Equipo legal de SPDX: para aceptar se requiere acuerdo de 3 integrantes (al menos uno abogado) y que no haya objeciones | Comité de licencias y decisión del directorio |
| Plazo que informa | Sin plazo fijo; puede cerrarse si quien propone no responde en 3 meses | Fecha de decisión habitual: 60 días desde el envío (30 para una versión revisada), prorrogable |
| Si no se acepta | Se puede identificar como `LicenseRef-nombre` | No se presenta como licencia aprobada por OSI |

**Para una licencia nueva, OSI pide:** el texto completo en texto plano (en inglés, o con traducción certificada), la afirmación de que cumple la Open Source Definition, un nombre único preferentemente con versión, el identificador si existe, los proyectos que la usan, la identidad y contacto de quien la mantiene y de quien la envía, qué vacío llena, comparación con las licencias aprobadas más parecidas y la revisión jurídica que tuvo. OSI distingue la licencia «legacy» (en uso al menos cinco años en más de veinte proyectos de entidades distintas) de la nueva.

**Lista de trabajo antes de enviar:** nombre, identificador, versión, responsable, texto completo, objetivo y justificación, diferencias con las existentes, repositorios que la usan, permisos, obligaciones, restricciones y excepciones, y compatibilidad con otras.

Fuentes consultadas el 24 de diciembre de 2026 (referencias técnicas, no organismos del Estado): [proceso de revisión de OSI](https://opensource.org/licenses/review-process) y [solicitud de una licencia nueva en SPDX](https://github.com/spdx/license-list-XML/blob/main/DOCS/request-new-license.md). Los requisitos cambian: se releen antes de enviar. Ninguno de los dos procesos reemplaza la inscripción en el registro de derechos de autor ni valida las cláusulas ante la ley chilena.

## Lista para revisar una licencia

1. ¿Quién es el titular y puede licenciar? ¿Hay trabajadores, contratistas o encargos sin escrito?
2. ¿Qué programa y qué versiones cubre, con su documentación?
3. ¿Qué usos concede expresamente? Lo demás no se presume concedido.
4. ¿Plazo, territorio, remuneración, forma de pago y número de usuarios o copias?
5. ¿Qué componentes de terceros incluye y bajo qué licencias?
6. ¿Garantías, límites de responsabilidad y soporte?
7. ¿Datos que trata el programa y quién responde por ellos?
8. ¿Cómo termina y qué pasa con las copias y los datos?
9. ¿Ley aplicable, tribunal o arbitraje, y vigencia de cada norma citada?

## Caso FICTICIO para practicar

Una empresa FICTICIA encarga una aplicación a una persona independiente. No firman nada sobre propiedad. La aplicación incorpora una biblioteca con licencia copyleft y la empresa quiere venderla cerrada. Identifica quién es titular, qué obligación arrastra la biblioteca, qué documentos faltaron y qué habría que verificar antes de distribuir.

## Pendiente de verificar

- Tratamiento tributario de las licencias (IVA e impuesto adicional).
- Reglas de protección del consumidor aplicables a contratos aceptados en línea.
- Protección de datos personales en servicios en línea, con la norma vigente en la fecha de uso.
- Alcance de la patentabilidad de invenciones que incluyen programas.
- Texto y efectos de cada licencia abierta: se lee la licencia concreta, por ejemplo en [SPDX](https://spdx.org/licenses/) u [Open Source Initiative](https://opensource.org/licenses), que son referencias técnicas y no fuentes oficiales del Estado.

El registro de derechos de autor se consulta en el [Departamento de Derechos Intelectuales](https://www.propiedadintelectual.gob.cl).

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
