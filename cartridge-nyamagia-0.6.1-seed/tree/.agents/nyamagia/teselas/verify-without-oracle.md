---
id: TE-VERIFY-WITHOUT-ORACLE
kind: tesela
maturity: seed
version: 0.1.0
---

# Verificar sin oráculo

**Concepto.** Cuando no hay una única respuesta correcta (varios óptimos, tolerancias, recalcular
cuesta tanto como la tarea), verificá con una arquitectura **por capas**: una base ancha y barata
de chequeos estructurales, luego micro-casos calculados a mano, luego el adaptador real, luego
punta a punta — decreciente hacia arriba. Y: **«todo pasó» y «la suite está bien formada» son
datos distintos** — una suite verde puede tener un hueco visible. De la *pirámide de pruebas*,
cap. 18.1 del libro.

**Palanca.** Construí la base barata ancha; no confundas contar pruebas con cubrir el significado.

**Qué la encarna acá (lente, no código).** Nuestro proof-first; el `doctor` como base estructural
barata bajo pruebas de integración más caras; «no detected effect» es resultado válido.

**Límite y falsador.** Lente (interpretación). Si hay un oráculo verdadero y barato, usalo. La
proporción 4-3-2-1 es heurística editorial, no universal.

**Ejemplo genérico (mazo agnóstico).** Muchos unit tests arriba y cero integración: verde pero mal
formado.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md);
`paired_with` [TOOL-NYAMAGIA](../tools/README.md) (el `doctor` es esa base estructural).
Procedencia: *Modelar para decidir*, cap. 18.1.
