---
id: SP-GLOSARIA
kind: spell
maturity: seed
version: 0.1.0
---

# Glosaria — update the documentation (XML-docs, README) of the code that changed, in the repo's language and tone

**Etymology.** `Glosaria` is built on Greek *glossa* (tongue, gloss): keeping the documentation the living gloss of the code. Authored Nyamagia ending `-ia`. No ancient spell or Classical inflection is claimed.

## Invocation and context

`glosaria — update the documentation (XML-docs, README) of the code that changed, in the repo's language and tone`. This conjuro wraps a **repo-specific capability**: its canonical form is local to this instance, not portable like the method conjuros, and it is usually invoked by [Ferralia](ferralia.md) as a step of an authorized task.

Sync the documentation with the code that changed. Precise and in the repo's style, no filler.

## When to use / when NOT
- USE: after a change that alters public behavior or the contract of a documented member.
- DON'T use: to auto-document the WHOLE repo, nor for docs that add nothing.

## Style context (confirm with read_file)
- This repo documents **in Spanish**, concise, explaining the WHY (not the obvious what). Look at any file under
  `src/AngelNaira.Pipeline/CodeWorkspace/` as an example of the tone (comments that explain decisions, not narrate).
  Match the language and tone the repo already uses — don't introduce a second language mid-file.

## Procedure
1. See what changed: `run` `git diff` (or review the touched files).
2. Update the `///` (XML-doc) of the members whose behavior/signature changed. Keep `<see cref="…">`
   pointing at symbols that EXIST (a broken ref emits a warning).
3. If PUBLIC behavior changed, update the corresponding README/doc (same language and tone).
4. Don't document the obvious; document the non-obvious (why, invariants, gotchas).

## Verification
- `run`: clean `dotnet build` (no broken `<see cref>` warnings that you introduced).
- No doc is left CONTRADICTING the code (a lie is worse than an absence).

## Anti-patterns
- ❌ Auto-generated XML-docs with no value ("Gets or sets the X").
- ❌ Leaving a doc that describes the OLD behavior (contradicts the new code).
- ❌ `<see cref>` to symbols you renamed/deleted (breaks with a warning).
- ❌ Switching languages (document in the repo's language, matching the rest of the codebase).

## Limits and closure

Glosaria activates nothing and grants no permission; it prepares reviewable work. Being repo-specific, it does not travel in the agnostic cartridge, though it travels in the seed profile with the rest of the stack.

**Dependencies:** [bridge](../contracts/bridge.md), [grammar](../GRAMMAR.md), [Ferralia](ferralia.md).

**Origin (seed).** Converted 2026-12-01 from the `doc-sync` capability under RM-026, giving it a witchy name and etymology to make it a conjuro consistent with the others; the technical method is preserved.
