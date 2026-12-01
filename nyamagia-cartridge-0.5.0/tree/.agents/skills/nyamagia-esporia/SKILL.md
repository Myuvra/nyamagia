---
name: nyamagia-esporia
description: "Package this instance's completed work and agnostic learnings into a portable, versioned cartridge (with an agnostic deck equivalent to the project deck); prepares locally, does not publish."
triggers: [esporia, empaquetar, cartucho, portable, version, mazo, exportar]
---

# Esporia

When these sources are not already present and current in this context, read
[the index](../../nyamagia/INDEX.md), [the bridge](../../nyamagia/contracts/bridge.md),
[the grammar](../../nyamagia/GRAMMAR.md) and
[the canonical spell](../../nyamagia/spells/esporia.md). Reuse current context;
reload changed sources.

## Package a cartridge

1. Select agnostic canon + agnostic realemas only; exclude domain code, project
   memory and identity, runtime state, host projections, and anything a transfer
   note marks as having no equivalent.
2. Generate the agnostic deck from the project deck: same learnings, generic
   examples; check equivalence card by card.
3. Write `manifest.json` (version, nodes, provenance, license) with `LICENSE`/`NOTICE`.
4. Report the exclusion ledger. Refuse a cartridge that ships domain as universal.

This adapter prepares a local, reviewable cartridge. It does not push, publish or
deploy, and activates nothing in another instance. State what could not be verified.
