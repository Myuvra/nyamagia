---
id: TE-SHADOW-PRICE
kind: tesela
maturity: seed
version: 0.1.0
---

# El precio sombra

**Concepto.** El precio sombra es cuánto mejora el objetivo por cada unidad que aflojás una
restricción **activa** (el valor marginal del cuello de botella). Pero vale sólo dentro de un
**rango de sensibilidad local**, y las sensibilidades de a un dato por vez **no se componen**: dos
cambios simultáneos pueden cruzar la frontera y cambiar la base. Un cuello no activo tiene precio
sombra cero. De *precios sombra y análisis de sensibilidad*, cap. 6 del libro.

**Palanca.** Medí dónde aflojar rinde más y usá la estimación sólo dentro de su rango; no la
extrapoles a cambios combinados.

**Qué la encarna acá (lente, no código).** Cuantifica `TE-NONOBVIOUS-LEVERAGE`: no sólo «la palanca
no es obvia», sino *cuánto* vale cada cuello —con la salvedad de que es local.

**Límite y falsador.** Lente (interpretación). Si aflojar la restricción no mejora el objetivo
(no estaba activa), su precio sombra es cero. La dualidad LP queda en el libro.

**Ejemplo genérico (mazo agnóstico).** Estimar cuánto throughput ganás sumando un worker — válido
hasta que otro recurso pasa a ser el cuello.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md);
`paired_with` `TE-NONOBVIOUS-LEVERAGE`. Procedencia: *Modelar para decidir*, cap. 6.2–6.4.
