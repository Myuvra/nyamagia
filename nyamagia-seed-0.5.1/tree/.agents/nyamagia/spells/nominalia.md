---
id: SP-NOMINALIA
kind: spell
maturity: seed
version: 0.1.0
---

# Nominalia — rename a symbol across the whole repo safely (find_references + apply_patch + verify)

**Etymology.** `Nominalia` is built on Latin *nomen* (name; the Roman *Nominalia* naming-day rite): the rite of renaming a symbol without breaking its references. Authored Nyamagia ending `-ia`. No ancient spell or Classical inflection is claimed.

## Invocation and context

`nominalia — rename a symbol across the whole repo safely (find_references + apply_patch + verify)`. This conjuro wraps a **repo-specific capability**: its canonical form is local to this instance, not portable like the method conjuros, and it is usually invoked by [Ferralia](ferralia.md) as a step of an authorized task.

Rename a symbol (class/method/variable) across the whole repo without breaking anything. The reference graph is
**name-based, not semantic** (VSCode-without-LSP style) → watch out for homonyms.

## When to use / when NOT
- USE: change the name of a symbol used in several places.
- DON'T use: trivial single-file renames (edit directly with apply_patch and build).

## Procedure
1. `find_symbol <old>` → where it is DEFINED (so you don't confuse it with homonyms).
2. `find_references <old>` → ALL usages (multi-language), with file:line. Complement with `search`
   (grep) in case the graph misses a usage in strings/other languages.
3. `read_file` each site to confirm it IS the same symbol (not another one with the same name in a different scope).
4. `apply_patch` in each file (exact block). Start with the definition, then the usages.
5. `run` `dotnet build` (and `npm run build` if you touched the front). Read the errors: they're almost always usages
   the graph did NOT capture (homonyms, another language, reflection/strings) → finish them off.
6. Repeat build until clean + run the nearby tests.

## Verification
- `run`: clean build + green tests.
- `search <old>` → **0 occurrences** of the old name (unless it's a legitimate homonym of ANOTHER symbol).

## Anti-patterns
- ❌ Blindly trusting `find_references` for non-C# languages (it can have false positives/negatives).
- ❌ Renaming inside strings/comments by accident (verify each apply_patch).
- ❌ Not building afterwards (a missed usage breaks compilation and you don't notice).
- ❌ Renaming a homonym from another scope believing it's the same symbol.

## Limits and closure

Nominalia activates nothing and grants no permission; it prepares reviewable work. Being repo-specific, it does not travel in the agnostic cartridge, though it travels in the seed profile with the rest of the stack.

**Dependencies:** [bridge](../contracts/bridge.md), [grammar](../GRAMMAR.md), [Ferralia](ferralia.md).

**Origin (seed).** Converted 2026-12-01 from the `safe-rename` capability under RM-026, giving it a witchy name and etymology to make it a conjuro consistent with the others; the technical method is preserved.
