---
id: TE-METAMORPHIC-TESTING
kind: tesela
maturity: seed
version: 0.1.0
---

# Probar por relaciones

**Concepto.** Cuando no podés verificar una salida absoluta, verificá una **relación** entre una
entrada y otra transformada: relajar el presupuesto → el objetivo no decrece; escalar el objetivo
×3 → valor ×3 con el mismo argóptimo; permutar variables → punto mapeado, valor invariante.
Agregá un **control negativo** (un cambio que *debería* romper la relación) para probar que el
chequeo mira lo correcto. Son condiciones *necesarias*, no pruebas completas. De las *pruebas
metamórficas*, cap. 18.3 del libro.

**Palanca.** Sin oráculo, afirmá invariantes y relaciones de transformación; validá el oráculo con
un control negativo.

**Qué la encarna acá (lente, no código).** Un cartucho de uno mismo debe dar cero candidatos en
Osmosia (invariante que verificamos). «Codificar y decodificar devuelve el original.»

**Límite y falsador.** Lente (interpretación). Si un defecto es común a la fuente y a la
transformada, la relación puede pasar y ocultarlo. Las relaciones específicas quedan en el libro.

**Ejemplo genérico (mazo agnóstico).** Ordenar dos veces una lista ya ordenada no la cambia.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md).
Procedencia: *Modelar para decidir*, cap. 18.3.
