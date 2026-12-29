<!-- cabecera:inicio -->
<div align="center">

# 🔎 Auditoría de cobertura contra LeyChile

**Integral Legal Studies Program · 100 módulos · 2.183 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-2.183-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-100-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](../docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

[🏠 Inicio](../README.md) · [📋 Clases](../curriculum/INDEX.md) · [🧭 Rutas por rol](../rutas/README.md) · [📖 Docs](../docs/README.md) · [🏛️ Fuentes](../docs/FUENTES-OFICIALES.md) · [❓ FAQ](../docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

Cruce entre el temario del programa y las dos clasificaciones oficiales de la **Biblioteca del Congreso Nacional (Ley Chile)**: los *Códigos de la República* y la *Legislación Temática*. Fecha de consulta: **20 de diciembre de 2026**. Datos en `data/auditoria/leychile.json`.

> ⚠️ **Qué prueba y qué no.** Comprueba que cada materia tiene **al menos una clase planificada**. No comprueba la profundidad, ni la vigencia de lo que dirá cada clase, ni leyes que no estén en esas clasificaciones. La búsqueda inicial fue por palabras clave y se corrigió leyendo los módulos a mano; sigue siendo una revisión de una sola persona asistida por IA, sin revisión de una persona experta.

## Fuentes consultadas

| Fuente | Qué se leyó | Dirección |
|---|---|---|
| Ley Chile · Códigos de la República | Lista de los 15 códigos vigentes y derogados que la BCN publica | `https://www.bcn.cl/leychile/Consulta/codigos` |
| Ley Chile · Legislación Temática | Lista de materias y submaterias con que la BCN agrupa las normas | `https://www.bcn.cl/leychile/Consulta/listado_n_sel?agr=2` |

## Los 15 códigos

| Código | Módulos donde se estudia |
|---|---|
| Código Civil | 20–26, 28 |
| Código Penal | 34–36 |
| Código del Trabajo | 48–50 |
| Código de Comercio | 52–53, 60, 69 |
| Código Tributario | 56–57 |
| Código de Procedimiento Civil | 30–31 |
| Código Procesal Penal | 37–40 |
| Código Orgánico de Tribunales | 14, 30, 33, 39, 81, 84 |
| Código de Aguas | 63, 70, 90 |
| Código de Minería | 63 |
| Código Aeronáutico | 69 |
| Código Sanitario | 65, 70 |
| Código de Justicia Militar | 94 |
| Código de Derecho Internacional Privado (Bustamante) | 74 |
| Código de Procedimiento Penal (derogado) | Cobertura mínima: es un código derogado; solo aparece como contexto histórico de la reforma procesal penal (verificar) |

## Materias de la Legislación Temática

| Materia (BCN) | Módulos donde se estudia |
|---|---|
| Incendios y emergencias de la naturaleza | 99, 95 |
| COVID-19, alertas sanitarias y estados de excepción | 99, 65 |
| Mujer, género y diversidad sexual | 91 |
| Protección a la maternidad | 48 |
| Prestaciones familiares y subsidios | 92 (los subsidios habitacionales están en el 64) |
| Regionalización y zonas extremas | 14 |
| Antártica chilena | 73 |
| Transformación digital del Estado (gobierno digital, IA, datos, firma electrónica, ciberseguridad) | 18, 33, 46, 85 |
| Actividad financiera (valores, seguros, crédito, banca) | 59, 60 |
| Adulto mayor | 66 |
| Bomberos | 99 |
| Cultura (artistas, fomento, patrimonio, audiovisual) | 48, 64, 67, 68, 70 |
| Delincuencia (régimen penitenciario, armas, reforma procesal penal) | 36, 37, 40, 47 |
| Discapacidad y accesibilidad universal | 66 |
| Educación (superior, escolar, técnico-profesional, especial) | 66 |
| Elecciones y financiamiento electoral | 89 |
| Empresas y PYMES | 52, 54 (ya existe una clase sobre empresas de menor tamaño; no era brecha) |
| Energía (nuclear, renovable, institucionalidad) | 63 |
| Extranjeros en Chile | 66 |
| Familia (matrimonio, mediación, justicia de familia, VIF, adopción, alimentos) | 26, 27, 32 |
| Fuerzas Armadas y de Orden y Seguridad | 40, 94 |
| Gobierno y Estado (probidad, municipalidades, acceso a la información, empresas del Estado) | 15, 16, 17, 18 |
| Aduanas | 45, 57, 76 |
| Impuestos | 56 |
| Infancia | 27, 47, 71 |
| Legislación laboral y seguridad social | 48, 49, 50, 92 |
| Medio ambiente (residuos, bosques, borde costero, animales, cambio climático) | 36, 62, 95 |
| Pesca y acuicultura | 95 |
| Pueblos originarios (consulta previa, CONADI, Rapa Nui) | 90 |
| Salud (mediación, GES, trasplantes, medicamentos, tabaco y adicciones) | 32, 65 |
| Servicios básicos (agua potable, gas, electricidad) | 63 |
| Transportes (terrestre, marítimo, aéreo, puertos) | 69 |
| Tratados de derechos humanos | 71, 72 |
| Vivienda, construcciones y urbanismo | 64 |
| Zonas francas | 76 |
| Reajuste del sector público; feriados y días nacionales | No aplica como clase propia: se tocan al estudiar remuneraciones públicas y jornada laboral (15, 48) |

## Brechas encontradas y cerradas

Materias oficiales que no tenían ninguna clase o solo una mención lateral y que se agregaron a módulos existentes (sin crear módulos ni bloques). Tras una revisión independiente se reubicaron las clases de cultura y se precisaron los títulos:

| Módulo | Materia agregada |
|---|---|
| 6, 78 | Inglés jurídico: lectura y escritura |
| 14 | Regímenes territoriales especiales: zonas extremas, territorios insulares y zonas rezagadas |
| 18 | Gobierno digital: identidad digital, interoperabilidad y procedimiento administrativo electrónico |
| 44 | Cooperación policial internacional: Interpol y canales informales |
| 63 | Energía nuclear |
| 65 | Código Sanitario y sumario sanitario; emergencias y alertas sanitarias; tabaco, alcohol y adicciones; medicinas complementarias; cementerios y servicios funerarios |
| 66 | Educación parvularia, técnico-profesional y especial; financiamiento de la educación |
| 64, 68, 70, 48 | Patrimonio cultural y Monumentos Nacionales (64); actividad audiovisual (68); institucionalidad cultural y fomento de las artes (70); trabajadores de las artes y la cultura (48) |
| 69 | Régimen portuario |
| 76 | Zonas francas y otros regímenes aduaneros especiales |
| 81 | Trayectorias profesionales del abogado; comparación de los sistemas de ingreso a los cargos de la justicia |
| 83 | Empleabilidad del abogado; puesta en marcha de un estudio propio |
| 62, 36 | Tenencia responsable de mascotas y animales de compañía; maltrato y crueldad contra animales |
| 92 | Asignación familiar y subsidio familiar |
| 90 | Rapa Nui |
| 92 | Cajas de compensación y crédito social |

## Lo que sigue sin cubrir esta auditoría

- **Leyes fuera de esas clasificaciones:** hay normas que no están agrupadas por tema en Ley Chile.
- **Profundidad:** que haya una clase no significa que cubra la materia. Los textos aún no están escritos.
- **Reformas en curso:** las materias en reforma (pensiones, aguas, procesal civil, tributario, entre otras) se tratan en general y con `PENDIENTE DE VERIFICAR`.
- **Brechas confirmadas en una segunda pasada** y cerradas: tenencia de animales y maltrato animal (módulos 62 y 36) y asignación y subsidio familiar (módulo 92). El estatuto de las empresas de menor tamaño ya estaba cubierto en el módulo 52.
- **Materias de la clasificación sin cruzar fila por fila:** libre competencia y consumidor, propiedad intelectual, telecomunicaciones, deporte, turismo y agricultura, seguros, mercado de valores, Registro Civil, fundaciones y voluntariado. Existen en el temario; falta el cruce explícito.
- **Otras fuentes de contraste:** mallas curriculares universitarias, programa de formación de la Academia Judicial y temarios de concursos públicos; aún no se han leído.

Ver también: [Matriz de cobertura](MATRIZ_COBERTURA.md) · [Fuentes oficiales](FUENTES-OFICIALES.md) · [Programa](PROGRAMA.md)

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
