---
id: SP-VESTIGIA
kind: spell
maturity: seed
version: 0.1.0
---

# Vestigia — turn a bug report into a test that FAILS (red) BEFORE touching the fix

**Etymology.** `Vestigia` is built on Latin *vestigium* (footprint, trace): capturing the bug's trace as a red test before any fix. Authored Nyamagia ending `-ia`. No ancient spell or Classical inflection is claimed.

## Invocation and context

`vestigia — turn a bug report into a test that FAILS (red) BEFORE touching the fix`. This conjuro wraps a **repo-specific capability**: its canonical form is local to this instance, not portable like the method conjuros, and it is usually invoked by [Ferralia](ferralia.md) as a step of an authorized task.

Faced with a bug: first write a test that REPRODUCES it red, confirm it fails for the right reason, and only
then (or leaving the red for the fix-loop) fix it. TDD on the bug.

## When to use / when NOT
- USE: "X doesn't work / gives a wrong result / breaks with Y". Any reported defect.
- DON'T use: a new feature (use `test-author`). If the bug already has a test covering it, don't duplicate.

## Procedure
1. Locate the suspect code: `semantic_search` with the symptom description, then `find_symbol`/`read_file`
   to read the exact logic. Understand the root cause BEFORE writing the test.
2. Write the MINIMAL test that triggers the bug (follow `test-author` for the style/project; prefer a PURE test).
   The assert must express the CORRECT expected behavior.
3. RUN it and CONFIRM it **fails** — and that it fails because of the bug, not something else (a typo in the test,
   an incomplete setup): `run` `dotnet test … --filter "FullyQualifiedName~<Class>"`. Read the message: is it the real symptom?
4. Apply the minimal fix in the prod code (`apply_patch`).
5. Run again: the same test now GREEN, and run the nearby suite so you don't break anything.

## Verification
- Before the fix: the new test FAILS (red) for the right reason.
- After the fix: the new test PASSES and you didn't break neighboring tests.

## Anti-patterns
- ❌ "Fixing" without reproducing — you don't know it was that, nor do you guard against the regression.
- ❌ A test that passes from the start (green before the fix): it proves nothing, redo it until it fails on the bug.
- ❌ A test that fails for a reason other than the bug (setup/typo) and believing you reproduced it.

## Limits and closure

Vestigia activates nothing and grants no permission; it prepares reviewable work. Being repo-specific, it does not travel in the agnostic cartridge, though it travels in the seed profile with the rest of the stack.

**Dependencies:** [bridge](../contracts/bridge.md), [grammar](../GRAMMAR.md), [Ferralia](ferralia.md).

**Origin (seed).** Converted 2026-12-01 from the `bug-reproducer` capability under RM-026, giving it a witchy name and etymology to make it a conjuro consistent with the others; the technical method is preserved.
