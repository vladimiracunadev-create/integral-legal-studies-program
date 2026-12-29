<!-- cabecera:inicio -->
<div align="center">

# 📝 Cambios

**Integral Legal Studies Program · 100 módulos · 2.183 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-2.183-1d4ed8?style=flat-square)](curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-100-7c3aed?style=flat-square)](curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) · [📋 Clases](curriculum/INDEX.md) · [🧭 Rutas por rol](rutas/README.md) · [📖 Docs](docs/README.md) · [🏛️ Fuentes](docs/FUENTES-OFICIALES.md) · [❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

[← README principal](README.md) · [Roadmap](ROADMAP.md)

El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/) y el versionado es [SemVer](https://semver.org/lang/es/).

## [Sin publicar] — 2026-12-29

### Agregado
- **Cuatro módulos nuevos** en estado `planificada`: 10 Teoría política y del Estado, 19 Derecho económico, 29 Derecho procesal orgánico y 51 Derecho comercial: parte general y títulos de crédito, con guía de módulo, guía en su bloque, rutas y glosario.
- **52 clases** en 26 módulos existentes. El programa queda con 100 módulos y 2.183 clases. Detalle y equivalencias en [Ampliación curricular](docs/MIGRACION_AMPLIACION.md).
- **Módulo 03 · Derecho romano** (bloque A): 30 clases de contenido y 3 de cierre, en estado `planificada`, con guía de módulo, guía en el bloque, ruta «Derecho romano y tradición civil», 33 términos latinos al glosario y [matriz de cobertura](docs/COBERTURA_DERECHO_ROMANO.md).
- Script reproducible de renumeración (`scripts/migrar_numeracion.py`), con simulación, y [manifiesto de equivalencias](data/migraciones/2026-12-29-insercion-modulo-03.json) de las 2.026 clases anteriores.

### Cambiado
- **Segunda renumeración** (cuatro módulos): 10–17 pasan a 11–18, 18–26 a 20–28, 27–47 a 30–50 y 48–96 a 52–100. Se corrigieron referencias sin la palabra «módulo» que seguían en numeración antigua.
- **Numeración:** los antiguos módulos 03 a 95 son ahora 04 a 96; el número de clase dentro del módulo no cambia. Las entradas anteriores de este registro usan la numeración antigua y sus enlaces apuntan al mismo contenido en su ubicación nueva. Ver el [informe de migración](docs/MIGRACION_MODULO_03.md).

## [0.2.0] — 2026-12-18

### Agregado
- **Clases redactadas del bloque A**: [módulo 01](curriculum/modulos/modulo-01.md) (24), [módulo 02](curriculum/modulos/modulo-02.md) (13), [módulo 03](curriculum/modulos/modulo-04.md) (15), [módulo 04](curriculum/modulos/modulo-05.md) (16), [módulo 05](curriculum/modulos/modulo-06.md) (12), [módulo 06](curriculum/modulos/modulo-07.md) (14), [módulo 07](curriculum/modulos/modulo-08.md) (15), [módulo 08](curriculum/modulos/modulo-09.md) (13), de al menos 5.000 palabras con figuras SVG y navegación. Son borradores hechos con apoyo de IA, sin revisión experta; la jurisprudencia queda como `PENDIENTE DE VERIFICAR`.
- **Clases redactadas del bloque B**: [módulo 09](curriculum/modulos/modulo-11.md) (17), [módulo 10](curriculum/modulos/modulo-12.md) (26), [módulo 11](curriculum/modulos/modulo-13.md) (14), [módulo 12](curriculum/modulos/modulo-14.md) (24), [módulo 13](curriculum/modulos/modulo-15.md) (24), [módulo 14](curriculum/modulos/modulo-16.md) (19), [módulo 15](curriculum/modulos/modulo-17.md) (22), [módulo 16](curriculum/modulos/modulo-18.md) (14), de al menos 5.000 palabras con figuras SVG y navegación. Son borradores hechos con apoyo de IA, sin revisión experta; la jurisprudencia queda como `PENDIENTE DE VERIFICAR`.
- **Clases redactadas del bloque C**: [módulo 17](curriculum/modulos/modulo-20.md) (19), [módulo 18](curriculum/modulos/modulo-21.md) (18), [módulo 19](curriculum/modulos/modulo-22.md) (27), [módulo 20](curriculum/modulos/modulo-23.md) (30), [módulo 21](curriculum/modulos/modulo-24.md) (15), [módulo 22](curriculum/modulos/modulo-25.md) (20), [módulo 23](curriculum/modulos/modulo-26.md) (31), [módulo 24](curriculum/modulos/modulo-27.md) (19), [módulo 25](curriculum/modulos/modulo-28.md) (19), [módulo 26](curriculum/modulos/modulo-30.md) (32), [módulo 27](curriculum/modulos/modulo-31.md) (30), [módulo 28](curriculum/modulos/modulo-32.md) (36), [módulo 29](curriculum/modulos/modulo-33.md) (18), de al menos 5.000 palabras con figuras SVG y navegación. Son borradores hechos con apoyo de IA, sin revisión experta; la jurisprudencia queda como `PENDIENTE DE VERIFICAR`.
- **Glosarios al día con los bloques A y B:** 843 términos tomados de las 282 clases; suman 4.129 términos y 590 expresiones. Definiciones redactadas con apoyo de IA, sin contraste con fuente oficial ni revisión experta.
- **Glosarios al día con el bloque C:** 743 términos tomados de sus 314 clases; suman 4.872 términos y 590 expresiones. Definiciones redactadas con apoyo de IA, sin contraste con fuente oficial ni revisión experta.

### Cambiado
- **Numeración de clases por módulo:** cada clase se identifica como `MM-NN` (`01-01`, `62-07`) en lugar de un número corrido en todo el programa. Cambian el plan, las anclas (`#clase-MM-NN`), la navegación, las figuras, las guías de rutas y el catálogo. `validar.py` revisa ahora que ningún enlace a una clase quede roto. Los marcadores externos a las anclas antiguas dejan de apuntar a la clase.

### Agregado
- **Licencias de software (módulo 62):** la clase «Software, bases de datos y licencias abiertas» se amplía a 12 clases (titularidad, estructura de la licencia, contratos de usuario final, licencias abiertas, compatibilidad, desarrollo y servicio en línea, excepciones legales, infracciones, registro, creación de una licencia propia ante SPDX y OSI, y taller). Guía `docs/LICENCIAS_DE_SOFTWARE.md` con los artículos de la ley de propiedad intelectual leídos en Ley Chile, documentos, lista de revisión y caso FICTICIO. Glosarios: 13 términos, 3 pares y 5 equivalencias. El programa suma 11 clases.
- **Revisión independiente de los glosarios nuevos (71 hallazgos) aplicada:** se corrigieron definiciones y pares dudosos, traducciones y marcas de falso amigo, se asignó el módulo de teoría de la prueba a sus términos y se eliminaron 14 duplicados. Quedan 3.273 términos, 590 expresiones, 202 pares y 269 equivalencias. Varios contrastes se hicieron de memoria y no se cotejaron en Ley Chile.
- **Glosarios ampliados:** portada con guía de uso y figura, diccionario por letra, un glosario por cada bloque (`docs/glosarios/`), 202 conceptos frente a frente, 263 términos con «no confundir», 269 equivalencias inglés–español con falsos amigos, glosario de prueba, estadística y ciencias forenses, páginas de latinismos, siglas, actores, audiencias y escritos, y la sección «Términos de este módulo» en los 95 módulos. Suben a 3.287 términos (+161 de prueba y forense, +251 en los módulos con menos términos) y 590 expresiones (+173 siglas). Contenido escrito con apoyo de IA, sin contraste con fuente oficial ni revisión experta.
- **Fuentes sectoriales en `docs/FUENTES-OFICIALES.md`:** 16 organismos chilenos (aguas, obras públicas, salud, vivienda, agricultura, turismo, autoridad marítima y aeronáutica, telecomunicaciones, insolvencia, educación, forestal, mujer y equidad, previsión social, televisión, culturas), el Colegio de Abogados (gremial, rotulado como tal), la Cruz Roja y UNODC; se usan en las guías de los módulos 50, 57–65, 70, 77, 86, 87 y 90 y en los bloques E, F, G, H e I. Los dominios respondieron el 20 de diciembre de 2026; qué publica cada uno se verifica al desarrollar cada clase.
- **Navegación entre bloques, módulos y clases:** cada módulo tiene barra con módulo anterior y siguiente, su bloque, todos los bloques y el README principal; cada clase tiene ancla propia con clase anterior y siguiente (también entre módulos), salto a su módulo y a su bloque; cada bloque enlaza a todos sus módulos y las clases del bloque llevan directo a su ancla en el módulo.
- **Revisión independiente de las guías (3 revisores, 118 hallazgos) y correcciones:** se suavizaron o corrigieron afirmaciones jurídicas dudosas (existencia de la persona, asignaciones forzosas, control de decretos, «quiebra», concesión acuícola, reconocimiento de pueblos indígenas, entre otras), se arreglaron referencias cruzadas y prerrequisitos, se reescribieron cientos de descripciones genéricas, se quitó el lenguaje de «asesorar» y se cambiaron fuentes que no servían. Lo no verificable quedó como «se verifica en la fuente oficial». Siguen sin revisión de una persona experta.
- **Guía navegable de los 9 bloques y de los 95 módulos:** cada bloque (`curriculum/bloques/<A–I>/README.md`, más de 56.000 caracteres) explica de qué trata, por qué está en ese lugar de la ruta, qué enseña cada clase, conceptos clave, errores frecuentes, qué podrás hacer al terminar, cómo estudiarlo y fuentes oficiales, con dos figuras SVG por bloque. Cada módulo suma ahora el mismo estándar (más de 13.000 caracteres) con figura de recorrido (`assets/modulos/modulo-NN-recorrido.svg`). Texto en `data/bloques/` y `data/modulos/`, página generada por `scripts/bloques.py` y comprobada por `validar.py` (mínimo 5.000 caracteres, descripción de cada clase, sin números de ley ni de artículo). Enlazado desde el README. Texto escrito con apoyo de IA y **sin revisión de una persona experta**; las clases siguen planificadas.
- **Gobernanza y licencias:** `LICENSE` (MIT), `LICENSE-CONTENT.md` (CC BY-NC-SA 4.0), `DATA_LICENSES.md`, `ASSET_LICENSES.md`, `THIRD_PARTY_NOTICES.md`, `TRADEMARKS.md`, `LICENSING_AUDIT.md`, `NOTICE`, `CITATION.cff`.
- **Comunidad:** `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, `SECURITY_AND_ETHICS.md`, `SUPPORT.md`, `AGENTS.md`, plantillas de issues y de pull request.
- **Guías:** `docs/` con empieza aquí, guía del estudiante y del formador, método, competencias, ética, preguntas frecuentes, arquitectura, alcance, validación, pruebas y fuentes oficiales.
- **Auditoría de vacíos del temario:** bloque I con 11 módulos nuevos (84–94: electoral y partidos, pueblos indígenas, género y no discriminación, previsión social, organizaciones sin fines de lucro, defensa y justicia militar, pesca y mar, análisis económico y políticas públicas, sociología jurídica, estadística en la prueba, emergencias) y 125 clases insertadas en módulos existentes (penal, internacional, práctica, procesal, recursos, derechos reales, entre otras). Una segunda auditoría independiente agregó 16 de ellas y corrigió prerrequisitos y redacciones dudosas. Totales: 94 módulos y 1.648 clases.
- **Normas verificadas:** se leyeron en Ley Chile el Código Penal (arts. 214, 231, 247, 291 bis y ter) y la ley de fraude con tarjetas y transacciones electrónicas; se confirmó que existen el delito de usurpar el nombre de otro y el tipo penal de maltrato animal, y que la ley cubre las transferencias electrónicas. Registro en `docs/NORMAS_VERIFICADAS.md`; el Código Procesal Penal y la Ley General de Bancos siguen sin leerse.
- **Cuarta ronda de revisión:** se precisaron 4 títulos, se eliminó la clase sobre uso del espacio y del cuerpo en el juicio oral por solaparse con voz, lenguaje corporal y protocolo de sala, «prueba visual» pasó a «prueba audiovisual» en glosarios y matriz, y se rotularon como `PENDIENTE DE VERIFICAR` las reglas de actuaciones remotas del documento de espacios.
- **Revisión independiente de las 12 clases, el documento de espacios y los términos nuevos:** se precisaron 8 títulos (por ejemplo «prueba audiovisual» y «declaración a distancia»), se fusionó la clase de usurpación de identidad con la de suplantación ya existente, se movió «reuniones con el cliente» al módulo 78, se corrigieron 9 términos y el documento agrega normas de partida a verificar, el derecho a guardar silencio, intérprete y reserva de identidad.
- **Glosarios y matrices al día con las clases nuevas:** 15 términos (usurpación de identidad, reserva bancaria, prueba visual, tenencia responsable, asignación familiar, entre otros) y 3 expresiones; la matriz de cobertura incorpora cinco filas para los temas nuevos.
- **Software de investigación, prueba visual, datos bancarios, identidad, espacios y lenguaje:** 12 clases nuevas (software de análisis, prueba visual, datos bancarios, fraude con tarjetas, usurpación de identidad, sala de interrogatorio, juicio oral, ayudas visuales, lenguaje claro en la sala, protocolo de sala, declaración remota, reuniones con el cliente), 2 títulos precisados tras revisión, y el documento `docs/ESPACIOS_Y_LENGUAJE_EN_AUDIENCIAS.md`.
- **Brechas confirmadas:** de las tres posibles brechas de la auditoría, dos eran reales y se cerraron con 3 clases (protección y tenencia de animales, maltrato animal, prestaciones familiares y subsidios); el estatuto de empresas de menor tamaño ya existía en el módulo 47.
- **Revisión independiente de la auditoría, la guía y los términos nuevos:** tres revisores (IA, sin revisión de persona experta) cotejaron las 26 clases, la auditoría, la guía de carreras y los 21 términos. Se precisaron 16 títulos, se reubicaron 3 clases de cultura (módulos 59, 65 y 44), se fusionó una clase de inserción laboral en las trayectorias profesionales y se corrigieron 14 términos (entre ellos el ejemplo de «falsos amigos»). La guía cita ahora los artículos, incorpora inhabilidades, la quina de la Corte Suprema y el nombramiento de notarios, y corrige la atribución del año como juez letrado. La auditoría corrige asignaciones de módulos y anota las brechas por confirmar.
- **Glosarios y enlaces al día:** 18 términos nuevos (escalafón, lista de méritos, título de abogado, patrimonio cultural, cementerio, Interpol, falsos amigos, entre otros) y 3 expresiones; los dos documentos nuevos quedan enlazados desde el README, `EMPIEZA-AQUI.md` y `FUENTES-OFICIALES.md`; se corrige el conteo de actuaciones del README (418).
- **Guía de carreras jurídicas:** `docs/CARRERAS_JURIDICAS.md` explica cómo se llega a ser abogado y a los cargos del Poder Judicial según el texto del Código Orgánico de Tribunales leído en Ley Chile (20 de diciembre de 2026). Ministerio Público, Defensoría Penal Pública y demás cargos quedan `PENDIENTE DE VERIFICAR`.
- **Auditoría contra LeyChile:** se cruzó el temario con los 15 códigos y las materias de la Legislación Temática de la BCN (consulta del 20 de diciembre de 2026). Se agregaron 26 clases a módulos existentes: Código Sanitario y emergencias sanitarias, patrimonio cultural y artes, educación parvularia y técnico-profesional, energía nuclear, régimen portuario, zonas francas, Rapa Nui, gobierno digital, inglés jurídico, carreras jurídicas e inserción laboral del abogado, entre otras. Informe en `docs/AUDITORIA_LEYCHILE.md`.
- **Cobertura de doce temas transversales:** vacíos legales, delitos informáticos y con IA, errores al usar IA, jurisdicciones de otros países, seguimiento de casos, documentos válidos, responsabilidades de los entes de la justicia, medios de comunicación, ocultamiento de información, abuso de poder y corrupción. Se auditaron contra el temario y se agregaron clases a módulos existentes; tras la revisión independiente quedaron 65 netas (20 duplicadas eliminadas, 34 retituladas, 4 reubicadas) más 19 clases surgidas de las omisiones que señalaron los revisores (lagunas y silencio del legislador, delitos contra la administración de justicia, retiro urgente de contenido en plataformas, precedente en otros países de common law, nombramiento y remoción de jueces, deber de denunciar, auditoría de algoritmos judiciales, entre otras); tras una última revisión independiente de esas 19 clases (3 fusionadas, 13 retituladas y 6 omisiones nuevas, entre ellas tortura y apremios ilegítimos y obstrucción a testigos) el programa pasa a 1.977 clases, más tres registros al catálogo de actuaciones (arbitraje de inversión, mediación en salud y consumo, term sheet) y la fusión de dos registros duplicados.
- **Revisión independiente del catálogo:** seis revisores distintos de los redactores corrigieron unos 320 campos de los 416 registros (denominaciones chilenas, términos en inglés, mezclas entre Chile y EE. UU., una transacción mal descrita, una ley mal atribuida, el equivalente chileno del grand jury) y enriquecieron los registros breves. 141 marcos quedaron como PENDIENTE DE VERIFICAR. Sigue sin verificación normativa por una persona experta.
- **Integración de reuniones, audiencias y actuaciones:** catálogo de 416 actuaciones (`data/catalogo/*.json`, con exportación CSV) en 16 secciones —incluye 60 omisiones detectadas en una segunda revisión—, validador propio, matriz de trazabilidad, matriz de derecho procesal comparado, ciclo del caso en 28 etapas, glosario bilingüe, biblioteca documental, marco de casos y simulaciones, análisis audiovisual, agentes propuestos y fuentes de EE. UU. e internacionales. Se incorporaron **219 clases nuevas a módulos existentes** (sin crear bloques ni módulos); no hay texto de clase todavía. El catálogo se redactó con agentes de IA y **no tiene verificación normativa**: los marcos dudosos dicen PENDIENTE DE VERIFICAR.
- **Glosarios ampliados:** 2.827 términos (simple y jurídico) y 411 expresiones del foro, que cubren cada módulo (carpeta investigativa, apelación, divorcio, cuidado personal compartido, testamento, herencia, embargo, tipos de audiencia, resoluciones y actores del proceso, entre otros). **La ampliación pasó el validador pero aún no tiene revisión de fondo;** la primera tanda de 572 términos y 199 expresiones sí fue revisada.
- **Gestión de reuniones:** `docs/GESTION_DE_REUNIONES.md` con los tipos de reuniones y encuentros del abogado (cliente, contraparte, mediación, peritos, testigos, previas a audiencia, equipo, autoridades y a distancia), cada una con objetivo, preparación, agenda, errores y límites éticos, más la plantilla `templates/ACTA_DE_REUNION.md`.
- **Tres glosarios:** `docs/GLOSARIO_SIMPLE.md` (572 términos en lenguaje cotidiano), `docs/GLOSARIO_JURIDICO.md` (los mismos con definición técnica, confusiones frecuentes y módulos) y `docs/VOCABULARIO_FORENSE.md` (199 expresiones del foro: latinismos, fórmulas de escrito, expresiones de audiencia, jerga, siglas y abreviaturas), generados desde `data/glosario/*.json` y revisados por tres revisores independientes. `docs/GLOSARIO.md` es ahora el índice. Reemplazan al glosario semilla.
- **Coherencia:** el validador comprueba que las cifras de los documentos (módulos, bloques, rutas, clases, laboratorios) coincidan con el temario; se corrigieron `PROGRAMA`, `MATRIZ_COBERTURA`, `VALIDACION`, el README y las fuentes oficiales.
- **Persuasión y comunicación jurídica:** módulo 95 (16 clases: retórica, narrativa del caso, persuasión escrita, presencia bajo presión, entrevista con el cliente, negociación avanzada, comunicación pública, cómo escalar un caso y límites éticos de la persuasión), laboratorio 21 «Persuasión y negociación» y la ruta «Comunicación y persuasión jurídica». También: recurso de revisión (27), firma electrónica avanzada (29), reforma agraria y riego (65), nota cruzada entre los módulos 46 y 87 y fuentes de órganos autónomos separadas. Totales: 95 módulos, 1.671 clases, 47 rutas y 21 laboratorios.
- **Rutas y roles:** 46 guías de ruta por rol (20 nuevas: abogado de víctimas, liquidador concursal, regulador sectorial, electoral y político, pueblos indígenas, género, previsión, sin fines de lucro, justicia militar y defensa, recursos naturales y pesca, políticas públicas, emergencias, abogado municipal, abogado del Estado, defensor de la niñez, juez de policía local, fiscalizador laboral, abogado interno, derechos humanos y migratorio); 31 roles en `data/roles.json`; 20 organismos más en las fuentes oficiales.
- **Rutas sugeridas por rol:** 26 guías en `rutas/` (día a día, conocimientos, módulos núcleo en orden, clases clave, práctica, acceso y habilitación, límites éticos y mitos), con índice y matriz módulo × rol generados desde `data/rutas.json`. Incluye 4 roles nuevos: árbitro y mediador, perito judicial, policía y análisis de investigación, asesor legislativo.
- **Pie de página completo** (navegación, estrellas, firma) en todos los README y documentos, como en los programas hermanos; README principal con rutas por rol, instructores, calidad y CI, qué es y qué no es, idea fuerza y programas hermanos.
- **Currículo rediseñado:** 8 bloques y 83 módulos con número de clases variable según la materia (más 3 clases de cierre por módulo). Nuevos módulos (derechos fundamentales, transparencia y datos personales, ejecución penal, seguros, ética profesional, entre otros) y bloques reordenados. Fuente de verdad en `curriculum/temario/`; el plan, el índice y un README por módulo se generan de ahí.
- **Pie de página** generado en todos los README y documentos.
- **Visual:** portada, mapa de módulos, flujo de clase y una tarjeta SVG por módulo, originales.
- **Roles:** `data/roles.json` con competencias, límites, documentos y fuentes de los 21 roles.
- **Agentes:** 8 perfiles de apoyo en `agents/` (opcionales, solo texto).
- **Herramientas:** `run.py`, `scripts/` (construir, validar, figuras, enlaces), `tests/` y sitio web con MkDocs.
- **CI/CD:** workflows de pruebas, sitio en GitHub Pages, revisión mensual de enlaces y lint de Markdown.

### Cambiado
- `README.md` rehecho con portada, insignias, navegación, etapas y rutas.
- Plantillas, rúbrica, laboratorios, casos, fuentes, método y matriz de cobertura ampliados.
- `manifest.json` pasa de `0.1-planificacion` a `0.2.0`.

### Reemplazado
- El plan uniforme de 1.200 clases en 60 módulos de 20 (`plan_1200_clases.csv`) por el temario por bloques.

## [0.1] — 2026-10-02

- Plan base: 1.200 clases en 60 módulos, estándar de clase profunda, plantillas, fuentes, laboratorios y rutas.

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
