---
id: SP-ESPORIA
kind: spell
maturity: seed
version: 0.7.0
---

# Esporia — package this instance as a portable cartridge (a spore)

**Etymology.** `Esporia` is built on Spanish *espora* / Greek *sporá* (seed,
sowing): a propagule that travels and germinates elsewhere. Authored Nyamagia
ending `-ia`. It is distinct from [Germinia](germinia.md) (*germen*, a beginning
in place): Esporia is for departure and reseeding, not local growth. No ancient
spell or Classical inflection is claimed.

## Invocation and context

`esporia — <target version, e.g. 0.4.0> [perfil: agnostic | seed]`.

Use it to package this instance's completed, verified work into a portable cartridge
that can germinate Nyamagia in another repo — the lineage of the seed bundle,
Cartalia and Triangula's vendored realemas. Esporia has **two profiles**; the
modifier chooses how much travels and what the membrane strips.

**Nairalia is canonical in every cartridge.** The deck is hers, so the base
identity travels as a canonical **offered seed** in BOTH profiles (identity, DNA,
journal and preferences as base templates, from `cartridge/seed.json`). It is
offered, never imposed: the receiving repo adopts it, renames it or sets it aside
through its own reception. There is no identity-free cartridge; sharing only the
loose method deck would be a separate, explicit request.

## Profile `agnostic` (default) — the portable method

1. **Select the agnostic.** Include canon contracts (grammar, spells, workflows,
   roles, templates, schemas) and **only agnostic realemas/teselas**, per the
   curated `cartridge/agnostic.json`. Exclude domain code, project memory and
   identity narrative, runtime state, host projections, and anything a transfer
   note marks as having no equivalent outside this project.
2. **Report the exclusion ledger.** Name what was excluded and why. A cartridge
   that smuggles a project's domain as if universal is refused.

## Profile `seed` — the whole stack as an offered seed

For planting the living system in another repo with the **same capabilities and the
same base identity**, without rooting it in this repo's lived history. Per the
curated `cartridge/seed.json`:

1. **Include all active except.** The whole active stack travels — conjuros,
   workflows, skills, roles, contracts, grammar, templates, tools, host adapters,
   roadmap machinery and portable-continuity realemas — minus the two sets below.
2. **Drop the personal/local record.** The host entry (AGENTS.md), the reception
   record and the personal manifesto do not travel; the receiving repo authors its
   own during reception.
3. **Substitute identity by an offered seed.** Identity, DNA, journal and
   preferences travel as **base templates** (form kept, lived content and
   genealogy dropped). The base identity is offered, not imposed: the receiving
   repo runs its own reception/adoption and may keep, rename or replace it.
4. **Generalize, then scan residuals.** A configured map (`generalize` in
   `seed.json`) rewrites known personal and host terms into neutral forms in the
   **traveling copies only** (never the repo source) — **Nairalia is never
   generalized**; her identity is the canonical offered seed and travels whole. A
   conservative word-bounded scan then flags any **residual** personal term or email
   into a **SCRUB-LEDGER** for human review; a person decides before distribution.
   The same personal-term config applies to the `agnostic` profile, so the method
   cartridge is cleaned too.

## Variant `espigueo` — glean the living repository before packaging

Invoke `esporia espigueo — <target version>` when the intention is to prepare a
new `seed` cartridge only after the living repository has been searched for
transferable practices that Nyamagia does not yet represent. The profile is fixed
to `seed`; a request for `agnostic` uses ordinary Esporia after its own curated
review.

*Espigueo* is the action of *espigar*, gathering ears of grain field by field.
Nebrija's Spanish–Latin vocabulary records *espigar* as gathering ears and relates
the action to *spicilegium* ([RAE facsimile, p. 108](https://www.rae.es/sites/default/files/Archivos_de_la_BCRAE_Vocabulario_espnaol-latino_Nebrija.pdf#page=108)).
Here it is an operational metaphor: inspect every planned area, keep only findings
that survive evidence and decision, and package the seed afterwards. It does not
promise a literal copy of the repository or an exhaustive proof that no pattern
was missed.

### 1. Preregister the field

Record the target version, current Git revision, repositories and paths in scope,
an area map built from current code and documentation indexes, a finite source
budget per batch, exclusions, and the stop condition. A whole-repository request is
divided into resumable batches. Default each batch to Germinia prospección's bounds:
one area, up to three rounds and up to twelve distinct evidence sources.

The checkpoint names completed areas, sources consumed, decisions, proposal IDs,
the next batch and the packaging gate. The local adapter stores it outside active
contracts. `hilito` may resume that exact checkpoint; a repeated invocation does
not reread completed evidence without a changed source or question.

### 2. Prospect every planned area

Run [Germinia prospección](../workflows/prospeccion.md) per batch. Contrast stable
documentation, maintained code and tests, current catalog entries and relevant
roadmap/Git evidence. Use actual independent perspectives where the question needs
them and share the source budget. Do not treat pending files, archives or historical
spikes as backlog unless current authority links them as evidence.

For every finding choose the smallest valid outcome:

- reuse an active definition or correct a descriptive link when that preserves the
  meaning;
- route a missing domain realema through [Estratigrafia](estratigrafia.md), including
  its mandatory stable-docs, source/test and roadmap/Git layers;
- prepare an inactive Germinia/Evolution proposal for a demonstrated tesela,
  workflow, role, grammar or spell gap;
- record project-specific, personal, uncertain or non-transferable material in the
  exclusion ledger instead of generalizing it.

Zero candidates in an area is a complete result. A textual match, an unperformed
idea or a proposal created by this run is not evidence for another candidate.

### 3. Stop at the human decision gate

Review each concrete proposal with its full paths, exact content, consequences,
assessment, reservations and consent digest. The human may approve, reject, request
revision or defer each coherent decision. Espigueo never approves on her behalf and
never treats silence, fatigue or the desire to finish the seed as consent.

Apply only explicitly authorized bytes. A rejected or deferred proposal remains
visible. Packaging may continue only when every proposal produced by this Espigueo
run has a recorded decision and no relevant accepted change remains unapplied.

### 4. Reconcile the active stack

Run [Concordia](concordia.md) once across the accepted results. Reconcile affected
templates and consumers, update the registry and `WHATS-NEW.md` where the accepted
changes require it, and run the selected structural checks. Current active content,
not the amount of material inspected, defines what may enter the cartridge.

The packaging gate requires: all planned batches closed; no unresolved blocking
question; no ready proposal produced by this run; accepted changes applied; the
Nyamagia doctor green apart from explained external-context warnings; and the seed
curation spec reviewed against the active registry.

### 5. Package and inspect the seed

Run ordinary Esporia with `profile: seed` and the preregistered version and local
output path. Verify the manifest version/profile, included and substituted counts,
missing/inactive counts, hashes, `LICENSE`, `NOTICE.md`, `CREDITS.md`,
`WHATS-NEW.md`, and `SCRUB-LEDGER.md`. Any unexplained missing node, residual
personal term, license problem or changed source stops the package before it is
declared reviewable.

Return the local cartridge path, manifest digest, Git revision, included and
excluded summaries, scrub findings, decisions and remaining limits. Espigueo does
not publish, push, install or adopt the cartridge. Its first complete execution is
evidence for the variant; until then it remains a seed design.

## Limits, output and closure

Esporia prepares a **local, reviewable** cartridge; it does not push, publish or
deploy, and grants no permission. A later deliberate step distributes it. It
activates nothing in another instance. The `seed` profile touches identity-adjacent
material: its output is built for human review (the SCRUB-LEDGER) and is never
auto-distributed. Evidence: manifest hashes, the exclusion or scrub ledger.
Sealing a version may use [Sigilia](sigilia.md).

**Dependencies:** [Germinia](germinia.md), [Concordia](concordia.md),
[Sigilia](sigilia.md), [Guardiana](../roles/guardiana.md),
[Archivista](../roles/archivista.md).

**Origin (seed).** Designed 2026-11-30 under RM-026; realizes the portable
cartridge of RM-020. The `agnostic` profile and runtime were built and verified
2026-11-30; the `seed` profile was added the same day with both profiles verified
against this registry. 0.6.0 (2026-12-02) made both profiles **generalize** a
configured personal/host-term map in the traveling copies (Nairalia excepted) and
scan residuals; the repo source stays untouched. 0.7.0 proposes Espigueo on
2026-12-05 as a resumable, human-gated whole-repository prospection before seed
packaging; no complete execution is claimed yet.
