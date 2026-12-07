---
id: TE-ENGINE-IS-A-DETAIL
kind: tesela
maturity: seed
version: 0.1.0
---

# El motor es un detalle

**Concepto.** El solver/motor es un **detalle intercambiable detrás de un contrato**: un núcleo
funcional puro calcula, un caparazón imperativo toca el mundo. El sistema depende del *contrato*,
no del motor concreto. De la *inversión de dependencias* y el *núcleo funcional, caparazón
imperativo*, cap. 15 del libro.

**Palanca.** Programá contra el contrato; hacé que cambiar el motor no toque el núcleo.

**Qué la encarna acá (lente, no código).** Es literal nuestro modelo: un conjuro es el contrato,
el host/adapter es el detalle intercambiable; «skill ≡ conjuro» y las proyecciones del seamless.

**Límite y falsador.** Lente (interpretación). Si cambiar el motor obliga a cambiar el núcleo, la
inversión no es real.

**Ejemplo genérico (mazo agnóstico).** Una interfaz de repositorio con implementaciones de base de
datos intercambiables detrás.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md);
`paired_with` [la gramática](../GRAMMAR.md) (el corte conjuro=contrato / adapter=host es este patrón).
Procedencia: *Modelar para decidir*, cap. 15.
