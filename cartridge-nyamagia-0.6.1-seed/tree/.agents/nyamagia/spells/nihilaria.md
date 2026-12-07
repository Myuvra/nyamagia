---
id: SP-NIHILARIA
kind: spell
maturity: seed
version: 0.1.0
---

# Nihilaria — Revisar warnings de nulabilidad de C# y verificar que la corrección respete el contrato del caller.

**Etymology.** `Nihilaria` is built on Latin *nihil* (nothing, null): taming the null so no nullability warning remains. Authored Nyamagia ending `-ia`. No ancient spell or Classical inflection is claimed.

## Invocation and context

`nihilaria — Revisar warnings de nulabilidad de C# y verificar que la corrección respete el contrato del caller.`. This conjuro wraps a **repo-specific capability**: its canonical form is local to this instance, not portable like the method conjuros, and it is usually invoked by [Ferralia](ferralia.md) as a step of an authorized task.

Con Ferralia, obtené el código de warning, el archivo y el flujo real de llamadas. Distinguí una referencia que puede faltar de una limitación del análisis estático. Elegí el guard, el tipo nullable o la inicialización que preserve el comportamiento documentado. Antes de usar un valor por defecto, comprobá quién lo interpreta. Repetí el build del proyecto afectado y el test de borde si había un fallo de ejecución.

El playbook original de Claude y the code sandbox, `.claude/skills/nullable-hygiene/SKILL.md`, contiene ejemplos de Angel Naira. Verificá cada ejemplo contra el código vigente antes de reproducir su corrección.

## Limits and closure

Nihilaria activates nothing and grants no permission; it prepares reviewable work. Being repo-specific, it does not travel in the agnostic cartridge, though it travels in the seed profile with the rest of the stack.

**Dependencies:** [bridge](../contracts/bridge.md), [grammar](../GRAMMAR.md), [Ferralia](ferralia.md).

**Origin (seed).** Converted 2026-12-01 from the `nullable-hygiene` capability under RM-026, giving it a witchy name and etymology to make it a conjuro consistent with the others; the technical method is preserved.
