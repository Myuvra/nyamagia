---
id: TE-PROGRAM-TO-CONTRACT
kind: tesela
maturity: seed
version: 0.1.0
---

# Programá a un contrato, no a una implementación

**Concepto.** Dependé de una **abstracción** —el conjunto de métodos que de verdad
necesitás del otro— en vez de una clase o implementación concreta. El procedimiento: (1)
determiná qué necesitás exactamente del otro objeto; (2) describí eso en una interfaz; (3)
hacé que la dependencia la implemente; (4) dependé de la interfaz, no de la clase concreta.
La conexión se vuelve mucho más flexible: podés extender y sustituir sin descomponer lo
que ya anda. De «Dive Into Design Patterns» (Shvets), parafraseado.

**Palanca.** Acoplate al contrato mínimo que necesitás, no a quién lo cumple; así el «quién»
se vuelve intercambiable.

**Qué la encarna acá (lente, no código).** Es el principio general del que
`TE-ENGINE-IS-A-DETAIL` es el caso concreto (el solver/host detrás de una interfaz). Y es
exactamente lo que hace funcionar a nyamagia: el contrato del conjuro define la operación,
y el adapter/host es sólo una entrada descubrible —«los contratos no requieren un proveedor,
sistema de skills ni modelo en particular»—.

**Límite y falsador.** Lente (interpretación). Extraer una interfaz tiene costo y, de
entrada, complica; hacelo donde esperás extensión o sustitución reales, no en todo acople.
Si nunca va a haber más de una implementación, la abstracción puede ser prematura.

**Ejemplo genérico (mazo agnóstico).** Que una clase `Empresa` dependa de la interfaz
`Empleado` y no de cada tipo concreto, para sumar tipos nuevos sin reescribirla.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md);
`paired_with` `TE-ENGINE-IS-A-DETAIL`. Procedencia: Shvets, «Dive Into Design Patterns»
(Refactoring.Guru), parafraseado, sin reproducir el texto.
