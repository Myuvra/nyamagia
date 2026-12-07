---
id: TE-WHO-PAYS-UNCERTAINTY
kind: tesela
maturity: seed
version: 0.1.0
---

# ¿Quién paga la incertidumbre?

**Concepto.** El costo de equivocarse no está repartido de manera neutral. Exigir
demostración total antes de detener un riesgo, mientras se acepta evidencia mínima para
seguir como siempre, es una duda que **ya tomó partido sin declararlo**: beneficia a lo que
ya está ocurriendo. No actuar también produce consecuencias. Preguntar quién soporta la
incertidumbre —quién puede recuperarse de cada error, quién decidió cuánto riesgo ajeno es
tolerable— cambia la discusión. De «Descompilando el mundo» (the human), parafraseado.

**Palanca.** Decidí bajo incertidumbre sin clausurarla: acción proporcional, evidencia que
la sostiene declarada, lo que sigue sin resolverse a la vista, efectos vigilados y una vía
de revisión. Y preguntá explícitamente quién carga el riesgo mientras tanto.

**Qué la encarna acá (lente, no código).** Un [cambio revisable](../realemas/reviewable-change.md):
«una conclusión provisional lleva visibles sus condiciones de regreso» (*con esto sabemos,
haremos esto; si aparece X, revisamos*). Pariente de `TE-STAGGERED-COMMITMENTS` (escalonar
compromisos para cubrir la incertidumbre).

**Límite y falsador.** Lente (interpretación). La urgencia no vuelve verdadero todo reclamo
ni la emoción sustituye la evidencia. La asimetría del costo es parte del razonamiento, no
un reemplazo de él: sigue haciendo falta la mejor evidencia disponible.

**Ejemplo genérico (mazo agnóstico).** Ante una posible fuga, proteger el dato primero
—acción proporcional y reversible— mientras se investiga, en vez de exigir prueba total
mientras la exposición continúa.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md);
`paired_with` `RE-REVIEWABLE-CHANGE`. Procedencia: the human, «Descompilando el mundo»
(AGPL-3.0), parafraseado.
