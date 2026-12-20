<!-- cabecera:inicio -->
<div align="center">

# 🔎 Auditoría de cobertura contra LeyChile

**Integral Legal Studies Program · 95 módulos · 2.016 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](../CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-2.016-1d4ed8?style=flat-square)](../curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-95-7c3aed?style=flat-square)](../curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](../docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](../LICENSE-CONTENT.md)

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
| Código Civil | 17–23, 25 |
| Código Penal | 30–32 |
| Código del Trabajo | 44–46 |
| Código de Comercio | 47–48, 55, 64 |
| Código Tributario | 51–52 |
| Código de Procedimiento Civil | 26–27 |
| Código Procesal Penal | 33–36 |
| Código Orgánico de Tribunales | 12, 26, 29, 35, 76, 79 |
| Código de Aguas | 58, 65, 85 |
| Código de Minería | 58 |
| Código Aeronáutico | 64 |
| Código Sanitario | 60, 65 |
| Código de Justicia Militar | 89 |
| Código de Derecho Internacional Privado (Bustamante) | 69 |
| Código de Procedimiento Penal (derogado) | Cobertura mínima: es un código derogado; solo aparece como contexto histórico de la reforma procesal penal (verificar) |

## Materias de la Legislación Temática

| Materia (BCN) | Módulos donde se estudia |
|---|---|
| Incendios y emergencias de la naturaleza | 94, 90 |
| COVID-19, alertas sanitarias y estados de excepción | 94, 60 |
| Mujer, género y diversidad sexual | 86 |
| Protección a la maternidad | 44 |
| Prestaciones familiares y subsidios | 87 (los subsidios habitacionales están en el 59) |
| Regionalización y zonas extremas | 12 |
| Antártica chilena | 68 |
| Transformación digital del Estado (gobierno digital, IA, datos, firma electrónica, ciberseguridad) | 16, 29, 42, 80 |
| Actividad financiera (valores, seguros, crédito, banca) | 54, 55 |
| Adulto mayor | 61 |
| Bomberos | 94 |
| Cultura (artistas, fomento, patrimonio, audiovisual) | 44, 59, 62, 63, 65 |
| Delincuencia (régimen penitenciario, armas, reforma procesal penal) | 32, 33, 36, 43 |
| Discapacidad y accesibilidad universal | 61 |
| Educación (superior, escolar, técnico-profesional, especial) | 61 |
| Elecciones y financiamiento electoral | 84 |
| Empresas y PYMES | 47, 49 (ya existe una clase sobre empresas de menor tamaño; no era brecha) |
| Energía (nuclear, renovable, institucionalidad) | 58 |
| Extranjeros en Chile | 61 |
| Familia (matrimonio, mediación, justicia de familia, VIF, adopción, alimentos) | 23, 24, 28 |
| Fuerzas Armadas y de Orden y Seguridad | 36, 89 |
| Gobierno y Estado (probidad, municipalidades, acceso a la información, empresas del Estado) | 13, 14, 15, 16 |
| Aduanas | 41, 52, 71 |
| Impuestos | 51 |
| Infancia | 24, 43, 66 |
| Legislación laboral y seguridad social | 44, 45, 46, 87 |
| Medio ambiente (residuos, bosques, borde costero, animales, cambio climático) | 32, 57, 90 |
| Pesca y acuicultura | 90 |
| Pueblos originarios (consulta previa, CONADI, Rapa Nui) | 85 |
| Salud (mediación, GES, trasplantes, medicamentos, tabaco y adicciones) | 28, 60 |
| Servicios básicos (agua potable, gas, electricidad) | 58 |
| Transportes (terrestre, marítimo, aéreo, puertos) | 64 |
| Tratados de derechos humanos | 66, 67 |
| Vivienda, construcciones y urbanismo | 59 |
| Zonas francas | 71 |
| Reajuste del sector público; feriados y días nacionales | No aplica como clase propia: se tocan al estudiar remuneraciones públicas y jornada laboral (13, 44) |

## Brechas encontradas y cerradas

Materias oficiales que no tenían ninguna clase o solo una mención lateral y que se agregaron a módulos existentes (sin crear módulos ni bloques). Tras una revisión independiente se reubicaron las clases de cultura y se precisaron los títulos:

| Módulo | Materia agregada |
|---|---|
| 5, 73 | Inglés jurídico: lectura y escritura |
| 12 | Regímenes territoriales especiales: zonas extremas, territorios insulares y zonas rezagadas |
| 16 | Gobierno digital: identidad digital, interoperabilidad y procedimiento administrativo electrónico |
| 40 | Cooperación policial internacional: Interpol y canales informales |
| 58 | Energía nuclear |
| 60 | Código Sanitario y sumario sanitario; emergencias y alertas sanitarias; tabaco, alcohol y adicciones; medicinas complementarias; cementerios y servicios funerarios |
| 61 | Educación parvularia, técnico-profesional y especial; financiamiento de la educación |
| 59, 63, 65, 44 | Patrimonio cultural y Monumentos Nacionales (59); actividad audiovisual (63); institucionalidad cultural y fomento de las artes (65); trabajadores de las artes y la cultura (44) |
| 64 | Régimen portuario |
| 71 | Zonas francas y otros regímenes aduaneros especiales |
| 76 | Trayectorias profesionales del abogado; comparación de los sistemas de ingreso a los cargos de la justicia |
| 78 | Empleabilidad del abogado; puesta en marcha de un estudio propio |
| 57, 32 | Tenencia responsable de mascotas y animales de compañía; maltrato y crueldad contra animales |
| 87 | Asignación familiar y subsidio familiar |
| 85 | Rapa Nui |
| 87 | Cajas de compensación y crédito social |

## Lo que sigue sin cubrir esta auditoría

- **Leyes fuera de esas clasificaciones:** hay normas que no están agrupadas por tema en Ley Chile.
- **Profundidad:** que haya una clase no significa que cubra la materia. Los textos aún no están escritos.
- **Reformas en curso:** las materias en reforma (pensiones, aguas, procesal civil, tributario, entre otras) se tratan en general y con `PENDIENTE DE VERIFICAR`.
- **Brechas confirmadas en una segunda pasada** y cerradas: tenencia de animales y maltrato animal (módulos 57 y 32) y asignación y subsidio familiar (módulo 87). El estatuto de las empresas de menor tamaño ya estaba cubierto en el módulo 47.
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
