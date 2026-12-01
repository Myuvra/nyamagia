---
id: TE-COMPOSITION-OVER-INHERITANCE
kind: tesela
maturity: seed
version: 0.1.0
---

# Favorecé la composición sobre la herencia

**Concepto.** La herencia es la forma más obvia de reusar código, pero sus contras recién
aparecen cuando el sistema crece: una subclase carga toda la interfaz del padre aunque no la
use, queda fuertemente acoplada (un cambio en el padre rompe a los hijos), y reusar por
herencia en varias dimensiones provoca una **explosión combinatoria** de clases. La
alternativa es la composición: en vez de *ser-un*, *tener-un* —delegar el comportamiento a
piezas que podés combinar e incluso sustituir en runtime—. De «Dive Into Design Patterns»
(Shvets), parafraseado.

**Palanca.** Cuando una jerarquía crece en más de una dimensión o se acopla de más, cambiá
«es-un» por «tiene-un»: componé piezas pequeñas e intercambiables.

**Qué la encarna acá (lente, no código).** Las skills composite de nyamagia: un
comportamiento armado combinando member-skills intercambiables en vez de una jerarquía
rígida. Pariente de `TE-ENGINE-IS-A-DETAIL` (piezas detrás de una interfaz).

**Límite y falsador.** Lente (interpretación). La herencia no es el enemigo: para una
relación «es-un» genuina y estable, es la herramienta correcta. La composición agrega
indirección; usala cuando las dimensiones se multiplican, no siempre.

**Ejemplo genérico (mazo agnóstico).** Un catálogo de autos × tipo de motor × tipo de
navegación: en vez de una subclase por combinación, delegar motor y navegación a objetos
componibles.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md).
Procedencia: Shvets, «Dive Into Design Patterns» (Refactoring.Guru), parafraseado, sin
reproducir el texto.
