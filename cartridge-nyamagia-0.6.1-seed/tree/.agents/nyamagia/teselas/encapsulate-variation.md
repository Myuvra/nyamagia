---
id: TE-ENCAPSULATE-VARIATION
kind: tesela
maturity: seed
version: 0.1.0
---

# Encapsulá lo que varía

**Concepto.** Identificá las partes de un sistema que **van a cambiar** y aislálas de las
que se mantienen estables. El objetivo es minimizar el radio de impacto del cambio: si lo
que varía vive en su propio módulo, un cambio queda contenido ahí y no se derrama al resto.
Menos tiempo arreglando lo que se rompió, más tiempo construyendo. De «Dive Into Design
Patterns» (Shvets), parafraseado.

**Palanca.** Antes de construir, preguntá qué es probable que cambie; poné eso detrás de un
límite propio y dejá el núcleo estable ignorante de los detalles que varían.

**Qué la encarna acá (lente, no código).** Un cambio de alcance acotado es un cambio
revisable ([`reviewable-change`](../realemas/reviewable-change.md)); aislar lo que varía es
lo que mantiene el diff chico. Hermana de `TE-STRUCTURE-ENABLES-FLOW`.

**Límite y falsador.** Lente (interpretación). No todo varía: encapsular lo que en realidad
es estable agrega indirección sin beneficio (el libro lo advierte: a veces el código queda
sólo más complicado). Encapsulá donde el cambio es probable, no por reflejo.

**Ejemplo genérico (mazo agnóstico).** Sacar el cálculo de impuestos (que cambia por país y
por ley) a su propia función/clase, para que el flujo principal no tenga que tocarse cada
vez que cambia una tasa.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md);
`paired_with` `RE-REVIEWABLE-CHANGE`. Procedencia: Shvets, «Dive Into Design Patterns»
(Refactoring.Guru), parafraseado, sin reproducir el texto.
