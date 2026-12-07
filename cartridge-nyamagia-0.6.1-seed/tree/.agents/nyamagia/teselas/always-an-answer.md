---
id: TE-ALWAYS-AN-ANSWER
kind: tesela
maturity: seed
version: 0.1.0
---

# Siempre devolvé una respuesta

**Concepto.** En vez de devolver sólo «infactible/error», relajá las metas con **penalidades y
prioridades declaradas** y entregá la mejor respuesta parcial diagnosticada: cada meta conserva
unidad, escala, penalidad y prioridad, y el resultado se declara diagnóstico, no éxito silencioso.
De la *programación elástica / por metas*, cap. 8.3 del libro.

**Palanca.** Preferí un resultado parcial útil con trade-offs explícitos a una falla pelada.

**Qué la encarna acá (lente, no código).** Degradación elegante: la worklist de Osmosia con su
ledger de rechazo en vez de «nada»; un reporte que dice qué pudo y qué no.

**Límite y falsador.** Lente (interpretación). Si cualquier respuesta engañaría más que «no hay
respuesta», devolver una está mal. La formulación por metas queda en el libro.

**Ejemplo genérico (mazo agnóstico).** Una API que devuelve datos parciales con un flag claro de
modo degradado.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md).
Procedencia: *Modelar para decidir*, cap. 8.3.
