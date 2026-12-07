---
id: TE-IRREDUCIBLE-CONFLICT
kind: tesela
maturity: seed
version: 0.1.0
---

# El conflicto irreducible

**Concepto.** Cuando un sistema es infactible, no culpes al todo: encontrá el conjunto
**mínimo** de restricciones que se contradicen (retirá cualquier miembro y la factibilidad
vuelve). Irreducibilidad no es unicidad: un conflicto mínimo correcto no tiene por qué ser el
único ni enumerar todos. Del *subsistema infactible irreducible* (IIS), cap. 8.2 del libro.

**Palanca.** Reducí a la causa mínima antes de reparar; la reparación se decide sobre el núcleo,
no sobre el ruido.

**Qué la encarna acá (lente, no código).** Debuggear reduciendo al conjunto mínimo que falla
(un repro mínimo, un bisect), no acusando al sistema entero.

**Límite y falsador.** Lente (interpretación). Si al retirar cualquier miembro sigue fallando, el
conjunto no es irreducible. La maquinaria LP queda en el libro; viaja la disciplina de achicar al
conflicto mínimo.

**Ejemplo genérico (mazo agnóstico).** `git bisect` hasta el único commit culpable.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md).
Procedencia: *Modelar para decidir* (libro de optimización de the human y a companion), cap. 8.2.
