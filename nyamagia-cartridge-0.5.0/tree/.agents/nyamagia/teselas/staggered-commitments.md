---
id: TE-STAGGERED-COMMITMENTS
kind: tesela
maturity: seed
version: 0.1.0
---

# La escalera

**Concepto.** En vez de apostar todo a un horizonte (bullet) o sólo a los extremos (barbell),
**escaloná los compromisos en el tiempo** (ladder): algunos vencen y se revisan a pasos
regulares, cubriendo la incertidumbre de timing y manteniendo flujo y flexibilidad sin tener
que adivinar el futuro. De *barbell / bullet / ladder*, cap. 5.4 del libro.

**Palanca.** Repartí el paso en el tiempo; que siempre haya un peldaño próximo a revisar, en
vez de un único salto grande.

**Qué la encarna acá (lente, no código).** Cortes escalonados y reversibles (las fases de
RM-006); no apostar toda la migración a un paso monolítico; renovaciones o revisiones rotativas.

**Límite y falsador.** Lente (interpretación). Si no hay incertidumbre de timing y un horizonte
es claramente el correcto, el costo de la escalera se desperdicia. Los detalles de carteras de
bonos quedan en el libro.

**Ejemplo genérico (mazo agnóstico).** Upgrades de dependencias escalonados para nunca enfrentar
un salto gigante y riesgoso.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md);
`paired_with` `RE-REVIEWABLE-CHANGE`. Procedencia: *Finanzas Fractales*, cap. 5.4.
