---
name: nyamagia-esporia
description: "Package this instance's completed work into a portable, versioned agnostic or seed cartridge; prepares locally, does not publish."
triggers: [esporia, espigueo, empaquetar, cartucho, portable, version, mazo, exportar, seed completo]
---

# Esporia

When these sources are not already present and current in this context, read
[the index](../../nyamagia/INDEX.md), [the bridge](../../nyamagia/contracts/bridge.md),
[the grammar](../../nyamagia/GRAMMAR.md) and
[the canonical spell](../../nyamagia/spells/esporia.md). Reuse current context;
reload changed sources.

## Package a cartridge

1. Select the profile and its curated spec. The agnostic profile carries the
   portable method plus Nairalia's offered identity seed; the seed profile carries
   the whole active stack plus that offered identity, subject to its drop,
   substitution, generalization and scrub rules.
2. Generate the cartridge with `cartridge.py`; do not hand-copy a tree or include
   pending/inactive nodes as though they were active.
3. Verify `manifest.json`, hashes, profile/version, license files, `WHATS-NEW.md`
   and the profile's exclusion or scrub ledger.
4. Refuse a cartridge that ships project domain or lived personal history as
   universal, or that has unexplained missing nodes or residuals.

## Adapter for `esporia espigueo`

Follow the canonical variant before invoking the package runtime. Fix the profile
to `seed`. Build the whole-repository area map from current indexes, then execute
Germinia prospección as bounded, deduplicated batches. Use Estratigrafia only for
realema gaps that have its mandatory three evidence layers.

Store the local resume checkpoint at
`.nyamagia/esporia/espigueo-<target-version>.md`. It records base revision, planned
and completed areas, source budgets, findings, proposal IDs and decisions, the next
batch, packaging-gate status and intended output path. The checkpoint is local
state, not an active contract or evidence that a batch ran. Use `hilito` to resume
it and revalidate changed sources.

Stop for explicit human decisions on every proposal created by the run. Do not
package while one of those proposals is ready without a decision, an accepted
change remains unapplied, or a blocking question remains. Unrelated historical or
stale proposals stay visible but do not become automatic blockers.

After decisions, run one Concordia over the accepted result, including template
and `WHATS-NEW.md` impact, then require a green Nyamagia doctor apart from explained
external-context warnings. Generate locally at
`.artifacts/cartridge-nyamagia-<target-version>-seed` unless the invocation names
another path. Inspect the manifest and `SCRUB-LEDGER.md`; never publish, install or
adopt as part of Espigueo.

Report changed paths with understandable summaries, evidence, excluded material,
pending decisions and the precise resume point. This adapter preserves the
canonical contract without adding permissions or activating proposals. State what
could not be verified.
