---
id: TE-CHARACTERIZATION
kind: tesela
maturity: seed
version: 0.1.0
---

# Fotografiá antes de refactorizar

**Concepto.** Antes de cambiar código que no entendés del todo, escribí **pruebas de
caracterización** que capturen su comportamiento *actual* (correcto o no), y después refactorizá de
a poco, cada paso con criterios de aceptación, conservando la compatibilidad de las interfaces. De
*hacer que dure*, cap. 19 del libro.

**Palanca.** Congelá el comportamiento observado como red de seguridad; cambiá en cortes chicos y
reversibles.

**Qué la encarna acá (lente, no código).** Nuestras migraciones reversibles y en cortes chicos (las
fases de RM-006; «retirar sólo con equivalencia probada»); byte-diffear la vista generada contra el
archivo previo antes de retirarlo.

**Límite y falsador.** Lente (interpretación). Si no hay comportamiento que preservar (greenfield),
caracterizar no aporta.

**Ejemplo genérico (mazo agnóstico).** Snapshot-testear una función legacy antes de tocarla.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md).
Procedencia: *Modelar para decidir*, cap. 19.
