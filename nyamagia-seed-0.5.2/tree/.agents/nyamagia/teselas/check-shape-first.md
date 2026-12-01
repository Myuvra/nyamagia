---
id: TE-CHECK-SHAPE-FIRST
kind: tesela
maturity: seed
version: 0.1.0
---

# Mirá la forma antes de resolver

**Concepto.** Chequeá la **forma** (identidades, cotas, firma de la matriz, unidades, procedencia)
**sin correr el motor caro** —rápido, sin solver— y hacé de la **localización exacta del fallo**
parte del contrato: una relación invertida no debe encender la alarma de dispersión; una unidad
equivocada no debe fingir que cambió el álgebra. De los *contratos estructurales sin solver*,
cap. 18.2 del libro.

**Palanca.** Separá las preguntas baratas (estructura) de las caras (ejecución); la alarma correcta
para el fallo correcto.

**Qué la encarna acá (lente, no código).** La validación prospectiva del registro (los edges
apuntan a nodos activos) antes de `apply`; lint/schema antes de la suite de integración.

**Límite y falsador.** Lente (interpretación). Si el fallo sólo se ve corriendo, un chequeo
estructural no lo atrapa. La firma de la matriz queda en el libro.

**Ejemplo genérico (mazo agnóstico).** Chequear el schema de la config antes de levantar el servicio.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md).
Procedencia: *Modelar para decidir*, cap. 18.2.
