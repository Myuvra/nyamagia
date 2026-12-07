---
id: TE-PRECISION-NOT-ACCURACY
kind: tesela
maturity: seed
version: 0.1.0
---

# El espejismo de la exactitud

**Concepto.** Un número de aspecto preciso vale lo que sus supuestos; precisión no es
exactitud. «Todo precio es hijo de supuestos.» Nombrá los supuestos, reportá el margen de
error y la dirección de la tendencia —no decimales falsos. La humildad del traductor. De
*valorar es traducir*, cap. 2.5–2.6 del libro.

**Palanca.** Mostrá los supuestos y el margen; que la precisión del número iguale a su
evidencia.

**Qué la encarna acá (lente, no código).** Una métrica con muchos decimales cuyas elecciones
de modelo (warmup, tamaño de muestra, la curva, el conteo de días) la deciden más que los
dígitos; el tipo de afirmación `calculation` ≠ realidad.

**Límite y falsador.** Lente (interpretación). Si los supuestos están explícitos y la
precisión del número iguala su evidencia, no es espejismo. La matemática del valor presente
queda en el libro.

**Ejemplo genérico (mazo agnóstico).** Un «p95 = 287,4 ms» cuyo warmup y tamaño de muestra lo
deciden más que los dígitos.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md);
`paired_with` `TE-THREE-TOLERANCES`. Procedencia: *Finanzas Fractales* (Kuro v2, con the human),
cap. 2.5–2.6.
