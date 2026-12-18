# Reglas de mantenimiento

- Identidad: **Integral Legal Studies Program**, programa integral de Derecho, justicia y práctica jurídica. Jurisdicción principal: Chile.
- Leer `README.md`, `docs/ESTANDAR_CLASE_PROFUNDA.md` y `curriculum/INDEX.md` antes de editar.
- Preservar la numeración de las 1.200 clases y los 60 módulos; ampliar sin renumerar. El número es un tronco estable, no un techo.
- **Nunca inventar** artículos, fallos, plazos, roles ni citas. Si no hay fuente oficial verificada, escribir `PENDIENTE DE VERIFICAR`.
- Toda norma lleva jurisdicción, número, publicación, vigencia y fecha de consulta. Toda sentencia, tribunal, rol y fecha.
- La IA nunca es fuente. Si se usó, declararlo.
- Casos ficticios siempre rotulados `FICTICIO`. Sin datos personales ni expedientes reales.
- Una lista o un resumen **no cuenta como clase**: solo lo que cumple el contrato de 26 puntos.
- Toda modificación de código requiere ejecutar `python run.py validar` y `python -m unittest discover -s tests`.
- Los archivos generados (`curriculum/modulos/`, `curriculum/INDEX.md`, `assets/`, cabeceras de `.md`) se regeneran con `python run.py construir`; no se editan a mano.
- No incrementar la versión ni crear un release sin autorización expresa.
- Consultar `PROMPT-MAESTRO.md` para ampliaciones.
