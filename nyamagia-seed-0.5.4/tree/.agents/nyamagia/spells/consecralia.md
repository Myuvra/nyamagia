---
id: SP-CONSECRALIA
kind: spell
maturity: seed
version: 0.1.0
---

# Consecralia — promote a FINISHED epic/spike from pending/ to permanent documentation in docs/ (rewritten as reference, not as a ticket ledger)

**Etymology.** `Consecralia` is built on Latin *consecrare* (to consecrate, to make lasting): consecrating finished work from pending into permanent documentation. Authored Nyamagia ending `-ia`. No ancient spell or Classical inflection is claimed.

## Invocation and context

`consecralia — promote a FINISHED epic/spike from pending/ to permanent documentation in docs/ (rewritten as reference, not as a ticket ledger)`. This conjuro wraps a **repo-specific capability**: its canonical form is local to this instance, not portable like the method conjuros, and it is usually invoked by [Ferralia](ferralia.md) as a step of an authorized task.

When an epic (or spike) in `pending/` is FINISHED, promote its durable knowledge to `docs/` as reference
documentation and retire the work ledger to `pending/archivo/`. It is NOT a plain `git mv`: an epic is written
as a ticket list ("I-01 DONE…") and that reads badly as reference — you must DISTILL it into "how it works now",
in the present tense.

## This repo's convention (confirm with read_file / list_files)
- `pending/` = NOT-implemented work (epics + spikes), with index `pending/README.md` and graveyard
  `pending/archivo/` for closed items.
- `docs/` = what's IMPLEMENTED, with index `docs/README.md`, in thematic subfolders (`docs/arquitectura/`,
  `docs/vision/`, `docs/fotos/`, …). Mixed naming: numbered (`09-internacionalizacion.md`) or by topic.
- This repo documents **in Spanish**, concise, explaining the WHY. Do NOT touch `export-skills-suite/` nor
  `implementacion-ideas-cognitivas/`.

## When to use / when NOT
- USE: an epic/spike with ALL its tickets ✅ DONE, build+tests green, that left a real feature in the code and
  deserves permanent reference.
- DON'T use: half-done work (leave it in `pending/`); nor a small change that doesn't warrant its own doc (update
  an existing doc with `doc-sync` instead of creating one).

## Procedure
1. **Confirm it's closed**: `read_file` the epic — all tickets ✅ DONE + a closing banner. If you doubt the real
   state, `run` `dotnet build` + the tests the epic mentions. If anything fails or is missing, STOP: you don't
   promote incomplete work.
2. **Pick the destination**: `list_files docs/` + `read_file docs/README.md`. Does it fit an existing subfolder or
   warrant a new one? If a doc on the topic already exists, prefer to UPDATE it (don't duplicate).
3. **Distill, don't copy**: `write_file` `docs/<subfolder>/<topic>.md` describing the IMPLEMENTED system in the
   present tense: what it does, how it's built, key files/pieces, decisions and gotchas a future reader needs.
   Strip the process jargon (I-01/DONE/estimates/suggested order). Follow the subfolder's naming + tone (look at a
   neighboring doc as a mold).
4. **docs index**: `apply_patch` `docs/README.md` adding the new doc's line where it belongs.
5. **Retire the ledger**: `run` `git mv pending/<EPIC>.md pending/archivo/` (it stays as a build record). If it had
   an associated audit spike that's already closed, move that too.
6. **Fix the links**: dropping one level into `archivo/` shifts the ledger's relative links (`../docs/…` →
   `../../docs/…`; `pending/` siblings → `../…`). And fix every INBOUND reference (`search` the file name in
   `*.md`) to point at the new path (or at the new `docs/` doc).
7. **pending index**: `apply_patch` `pending/README.md` marking the epic ✅ / removing it from the active list,
   with a link to `archivo/` and to the new `docs/` doc.

## Verification
- `search` the ledger's old name in `*.md` → 0 broken links (all to `archivo/` or `docs/`).
- The new `docs/` doc reads as REFERENCE (present tense, no tickets) and is in `docs/README.md`.
- The epic is no longer at the root of `pending/`; `pending/README.md` reflects the closure.
- If you touched anything compilable while confirming, `run` clean `dotnet build`.

## Anti-patterns
- ❌ `git mv pending/EPIC.md docs/` without rewriting — a ticket ledger is NOT reference documentation.
- ❌ Promoting a half-done epic (or without verifying build/tests): `docs/` is "what's implemented".
- ❌ Leaving dangling links: moving a `.md` breaks ALL its relative links and inbound refs. Verify with `search`.
- ❌ Duplicating a doc that already exists in `docs/` instead of updating it.
- ❌ Switching languages or inventing a new subfolder when it fits an existing one.

## Limits and closure

Consecralia activates nothing and grants no permission; it prepares reviewable work. Being repo-specific, it does not travel in the agnostic cartridge, though it travels in the seed profile with the rest of the stack.

**Dependencies:** [bridge](../contracts/bridge.md), [grammar](../GRAMMAR.md), [Ferralia](ferralia.md).

**Origin (seed).** Converted 2026-12-01 from the `epic-promote` capability under RM-026, giving it a witchy name and etymology to make it a conjuro consistent with the others; the technical method is preserved.
