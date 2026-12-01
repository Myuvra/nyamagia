---
id: TE-THREE-TOLERANCES
kind: tesela
maturity: seed
version: 0.1.0
---

# Las tres tolerancias

**Concepto.** La tolerancia de **medición** (qué cuenta como «igual» numéricamente), el umbral de
**política** (qué es aceptable para la decisión) y la precisión de **presentación** son tres objetos
distintos, cada uno con su unidad y procedencia. Confundirlos engaña: un residuo de 0,00005 g pasa
la regla numérica pero no una política de 0,00001 g; y al convertir unidades hay que convertir
**también** la tolerancia, o la política se vuelve mil veces más permisiva. De *escala, residuos y
tolerancias*, cap. 8.5 del libro.

**Palanca.** Conservá medición, política y presentación como objetos separados con unidad; convertí
la tolerancia junto con la cantidad.

**Qué la encarna acá (lente, no código).** Emparenta con la doble lectura: comparar «igual dentro de
tolerancia» exige que la tolerancia y la cantidad compartan unidad y escala.

**Límite y falsador.** Lente (interpretación). Si hay una sola tolerancia consistente y sin unidades,
la distinción no muerde.

**Ejemplo genérico (mazo agnóstico).** Comparar dos timestamps con una tolerancia en segundos cuando
uno está en milisegundos: el chequeo queda sin sentido.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md);
`paired_with` `TE-EXPORT-DOUBLE-READ`. Procedencia: *Modelar para decidir*, cap. 8.5.
