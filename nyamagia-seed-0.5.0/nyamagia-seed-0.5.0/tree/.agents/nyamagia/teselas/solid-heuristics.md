---
id: TE-SOLID-HEURISTICS
kind: tesela
maturity: seed
version: 0.1.0
---

# SOLID como checklist, no como dogma

**Concepto.** Cinco heurísticas de diseño (Robert Martin) para que un sistema sea más
comprensible, flexible y mantenible, útiles como lente de revisión más que como reglas
rígidas:
- **S** — una pieza, una sola razón para cambiar (responsabilidad única).
- **O** — abierta a la extensión, cerrada a la modificación (extendé sin tocar lo que ya anda).
- **L** — un subtipo tiene que poder sustituir a su base sin romper a quien la usa.
- **I** — interfaces chicas y enfocadas; nadie debería depender de métodos que no usa.
- **D** — dependé de abstracciones, no de concreciones.

El propio libro advierte: aspirá a ellas, pero sé pragmático; aplicarlas todas a la vez y sin
criterio complica más de lo que ayuda. De «Dive Into Design Patterns» (Shvets), parafraseado.

**Palanca.** Cuando una pieza «se siente mal», pasala por las cinco preguntas; pero no las
impongas como dogma: el costo de la pureza también cuenta.

**Qué la encarna acá (lente, no código).** Un lente de [revisión](../workflows/specularia.md)
contra evidencia. **D** y **O** son primas de `TE-PROGRAM-TO-CONTRACT` y
`TE-ENCAPSULATE-VARIATION`: SOLID reúne varias de estas lentes en una regla mnemotécnica.

**Límite y falsador.** Lente (interpretación). No existe software exitoso que cumpla las
cinco al 100% a la vez; si aplicarlas complica sin reducir el costo real del cambio, estás
sobre-diseñando. La heurística sirve al cambio barato, no al revés.

**Ejemplo genérico (mazo agnóstico).** En una revisión, notar que una clase tiene dos
razones distintas para cambiar (viola **S**) y partirla, sólo si eso realmente baja el costo.

**Relaciones.** Propuesta por [Harvest Carnival](../workflows/harvest-carnival.md);
`paired_with` `SP-SPECULARIA`. Procedencia: Shvets, «Dive Into Design Patterns»
(Refactoring.Guru), parafraseado, sin reproducir el texto.
