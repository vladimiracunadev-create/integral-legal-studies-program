<!-- cabecera:inicio -->
<div align="center">

# 📦 Instalación y uso

**Integral Legal Studies Program · 100 módulos · 2.183 clases · Chile**

[![versión](https://img.shields.io/badge/versión-0.2.0-e67e22?style=flat-square)](CHANGELOG.md) [![clases](https://img.shields.io/badge/clases-2.183-1d4ed8?style=flat-square)](curriculum/INDEX.md) [![módulos](https://img.shields.io/badge/módulos-100-7c3aed?style=flat-square)](curriculum/INDEX.md) [![jurisdicción](https://img.shields.io/badge/jurisdicción-Chile-b91c1c?style=flat-square)](docs/ALCANCE.md) [![contenido](https://img.shields.io/badge/contenido-CC%20BY--NC--SA%204.0-3fb950?style=flat-square)](LICENSE-CONTENT.md)

[🏠 Inicio](README.md) · [📋 Clases](curriculum/INDEX.md) · [🧭 Rutas por rol](rutas/README.md) · [📖 Docs](docs/README.md) · [🏛️ Fuentes](docs/FUENTES-OFICIALES.md) · [❓ FAQ](docs/PREGUNTAS_FRECUENTES.md)

</div>

---
<!-- cabecera:fin -->

[← README principal](README.md) · [Empieza aquí](docs/EMPIEZA-AQUI.md)

## Para estudiar: no instalas nada

Abre el [sitio web](https://vladimiracunadev-create.github.io/integral-legal-studies-program/) o lee los `.md` en GitHub. Empieza por [docs/EMPIEZA-AQUI.md](docs/EMPIEZA-AQUI.md).

## Para trabajar sin conexión

```bash
git clone https://github.com/vladimiracunadev-create/integral-legal-studies-program.git
cd integral-legal-studies-program
```

Los `.md` se leen con cualquier editor (VS Code, Obsidian, Typora).

## Para mantener el programa

Requiere **Python 3.11 o superior**. No hay dependencias en ejecución.

```bash
python run.py validar     # comprueba plan, módulos, enlaces internos y datos
python run.py construir   # regenera índices, READMEs de módulo, figuras y cabeceras
python run.py resumen     # muestra cifras y estado de las clases
python -m unittest discover -s tests -v
```

## Para construir el sitio localmente

```bash
pip install 'mkdocs-material==9.6.*' 'mkdocs<2'
python web/preparar.py
cd dist/sitio && mkdocs serve
```

## Windows, Mac y Linux

Todo funciona igual. En Windows usa `py` en lugar de `python` si es necesario.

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
