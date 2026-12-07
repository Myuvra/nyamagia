# Nyamagia local helper

`nyamagia.py` is a Python standard-library helper for observable work and reviewed contract changes. It reads Git state and writes local records or explicitly approved contract files. **It does not call an LLM, execute spells, create agents, stage files, commit, or push.** The active agent interprets the contracts and performs authorized work with available tools.

Use it after reviewed installation in the exact root of the receiving Git repository. A missing or changed accepted baseline is a condition to investigate. Use the reviewed adoption or reconciliation route; do not reset hashes to conceal the difference. See [the index](../INDEX.md), [Evolution](../contracts/evolution.md), and [reconciliation](../workflows/reconciliation.md).

## Invocation and inspection

All examples assume the current directory is the repository root and `python` selects Python 3. Put global options such as `--repo .` **before** the command. Replace all example IDs and descriptive placeholders with actual values.

```sh
python .agents/nyamagia/tools/nyamagia.py --repo . doctor
python -B -X utf8 .agents/nyamagia/tools/nyamagia.py --repo . pending
python .agents/nyamagia/tools/nyamagia.py --repo . spell concordia
python .agents/nyamagia/tools/nyamagia.py --repo . graph --focus SP-CONCORDIA --depth 1 --view mermaid
python .agents/nyamagia/tools/nyamagia.py --repo . graph --view json
```

- `pending` reads the local proposal queue. It lists the ID and title of each open proposal under `ready` or `stale`, using the same freshness check as `review`. Applied and withdrawn proposals are omitted. Drafts and roadmap candidates enter this queue through `propose` or `reconcile`. An unreadable record makes the command fail with exit code 2.
- `doctor` checks baseline drift, registry structure, language settings, and interrupted transactions. Exit 0 means those checks passed; exit 1 reports a failed doctor check; other command errors use exit 2.
- `spell NAME` displays a contract. It never performs that spell.
- `graph` reads declared nodes and relationships from `registry.json`. `--focus` takes a node ID; `--depth` accepts 0–5 and includes neighbors in either direction. The graph describes recorded design, not actual host permissions or a complete map of social consequences.

Neither a clean doctor result nor a digest establishes semantic truth or informed human agreement.

## A bounded work unit

Begin before the authorized edits:

```sh
python .agents/nyamagia/tools/nyamagia.py --repo . begin --label "Describe this work unit" --intent "State the authorized outcome" --realema RE-REVIEWABLE-CHANGE
```

Keep the returned `RUN-...` ID. The optional `--realema` flag may repeat, but each ID must be an existing registry realema. Begin records the current worktree, including preexisting edits, and the current framework. It does not authorize work.

The snapshot covers tracked files, nonignored untracked files, and protected paths even when ignored. It excludes local state, pending payloads, drafts, transaction journals, and bytecode. It records submodule commits, not submodule internals. Differences since the snapshot are not proof of which actor made them.

Inspect the effective changes at any point:

```sh
python .agents/nyamagia/tools/nyamagia.py --repo . report --run RUN-REPLACE
```

Copy [work-unit-notes.json](../templates/work-unit-notes.json) to `.agents/nyamagia/drafts/work-unit-notes.json` and fill it with observed information. Drafts are ignored by default. The template deliberately has empty required values: it is a shape to complete, not ready-made evidence.

In `files`, replace the illustrative key with **every changed full repository-relative path**, such as `src/example.py` only if that file actually changed. Use forward slashes; do not use absolute paths, `./`, or `..`. For each path provide a meaningful `summary` and one reconciliation `decision`:

| Decision | Meaning |
| --- | --- |
| `implemented` | Implemented within the authorized task. |
| `description-updated` | Corrected a description of observed reality. |
| `proposal-pending` | A normative difference remains in a named pending `proposal`. |
| `no-semantic-change` | Explain why the change does not alter meaning. |
| `blocked` | State the unresolved obstacle. |

Per-file `evidence` and `realemas` may add useful references. The top-level `evidence` must be a nonempty list of actual checks and results, including checks not run and their reasons where relevant. `effects` records meaningful external actions, ignored-file changes, or submodule effects that the snapshot cannot observe. Name their target, authority, and actual result. Record unresolved decisions in `unresolved`.

Choose `outcome`: `completed`, `completed-with-pending`, or `blocked`. A completed outcome cannot have unresolved items. If protected files changed, include `template_review` as `{"paths": [], "assessment": "..."}`: list inspected templates and explain the result, including a reason when none were affected.

```sh
python .agents/nyamagia/tools/nyamagia.py --repo . report --run RUN-REPLACE --notes .agents/nyamagia/drafts/work-unit-notes.json
python .agents/nyamagia/tools/nyamagia.py --repo . finish --run RUN-REPLACE --notes .agents/nyamagia/drafts/work-unit-notes.json
```

Review the report before finishing. Resolve missing summaries and unintended changes; unmatched notes deserve inspection. Finish requires a clean accepted contract baseline and records the declared reconciliation. It does not perform tests or validate the truth of the notes. The report and closed run are written under `.agents/nyamagia/state/`; repeating finish on a closed run is rejected.

## Propose and review an exact contract change

Draft proposed UTF-8 content under `.agents/nyamagia/drafts/`, leaving the active files untouched. Copy [proposal-spec.json](../templates/proposal-spec.json) into drafts and fill the title, reason, impact, evidence, template assessment, and concrete changes. Replace every `REPLACE` path.

For a `write` change, `path` is the protected destination and `source` is the repository-relative draft file. The helper captures its bytes into the proposal. For `delete`, the destination must exist and `source` must be absent. Each change needs a readable summary. Proposed and observed content, including accepted before-images when used, are limited to 2 MiB per proposal; divide larger changes into coherent review units.

```sh
python .agents/nyamagia/tools/nyamagia.py --repo . propose --spec .agents/nyamagia/drafts/proposal-spec.json
python .agents/nyamagia/tools/nyamagia.py --repo . review --id P-REPLACE
```

A v2 adoption explicitly enrolls files or marked blocks. Ordinary proposals can update enrolled paths and new normative definitions in Nyamagia's own tree. To port an existing agreement elsewhere, include `enroll: {"mode": "file"}` and a meaningful `enrollment_reason` in that change; unchanged bytes can be proposed when enrollment itself changes. A block-scoped change preserves text outside its markers. Whole-file migration must explicitly change that scope. Imported source documents can become adopted tree nodes without changing their location.

Other host skills do not join the baseline merely because their paths match a folder. Observed external context may need semantic review; it does not become an owned contract. A concrete pending proposal becomes stale when its observed context changes. Legacy v1 baselines retain their old scope until an explicit reviewed v2 adoption.

For material deliberation, optional `agent_assessment` records `status`, nonempty `reasons`, and `reservations` separately from the human decision. Status is `supported`, `supported-with-conditions`, `not-endorsed`, or `unable-to-evaluate`. An optional `decision_group` names a coherent set. Independent decisions can use separate exact proposals; selecting part of a package requires a newly prepared package/digest.

Review shows every target path, summary, full diff/content, consequences, template assessment, and consent digest. Read them together with any remaining uncertainty. A stale proposal needs refreshed bases and a new proposal; never update accepted hashes to disguise drift.

A pending proposal is inert data. Neither repeated reading, an agent's preference, a generated digest, nor the presence of a human name activates it. After the human has authorized that exact reviewed content:

```sh
python .agents/nyamagia/tools/nyamagia.py --repo . apply --id P-REPLACE --accept REVIEWED_CONSENT_DIGEST --by "ACTUAL HUMAN APPROVER" --evidence "ACTUAL AUTHORIZATION REFERENCE"
```

`--by` and `--evidence` record the decision; **they do not authenticate identity or manufacture approval**. Reuse existing explicit authorization when it covers these exact bytes and scope. If it does not, show the concrete proposal before seeking the remaining decision.

Apply checks the pending proposal, digest, framework, and file bases, then updates the targets and accepted baseline with transaction bookkeeping. It writes the decision receipt under `.agents/nyamagia/history/decisions/P-....json`. Check all paths and summaries returned, then perform Concordia's semantic review and [template reconciliation](../workflows/template-reconciliation.md). Append factual DNA when useful. Approved receipts may be versioned after normal content review; dormant, withdrawn, or historical proposals remain data rather than active instructions.

To withdraw a pending proposal without activating it:

```sh
python .agents/nyamagia/tools/nyamagia.py --repo . withdraw --id P-REPLACE --reason "State the actual reason"
```

## Reconcile accepted, observed and proposed states

If active contracts already diverge, use the same proposal shape with the reconciliation command:

```sh
python .agents/nyamagia/tools/nyamagia.py --repo . reconcile --spec .agents/nyamagia/drafts/reconciliation.json
python .agents/nyamagia/tools/nyamagia.py --repo . review --id P-REPLACE
```

`reconcile` creates inactive pending data and leaves the observed files and accepted baseline intact. Review shows the accepted scoped content, the currently observed full file and the proposed result, plus provenance. Supply `provenance` per change when known; otherwise keep that uncertainty explicit. You can propose accepting the observed bytes unchanged as a deliberate resolution. Other unresolved paths remain drift, and their existence remains visible after a partial resolution.

The v2 baseline stores recoverable accepted bytes under private state. For a legacy v1 baseline without them, supply `accepted_sources` as a mapping from each affected path to a recovered local draft whose bytes match its accepted hash. Do not invent that previous version. Reconciliation of legacy content does not silently migrate its scope.

A reviewed reconciliation uses the same `apply` command and actual human authorization as other changes. Changed targets, accepted base, framework or observed context make the proposal stale. Whole-file recovery of malformed block markers requires explicit enrollment and exact review. The [adoption workflow](../workflows/adoption.md) supplies the deliberation; this helper does not decide meaning or produce consensus.

## Retire a definition

Registry nodes have `status`: `active`, `pending`, `inactive`, `withdrawn`, or `superseded`. A superseded node requires `replacement`; unknown replacements and cycles are rejected. Retire or update active entries, wrappers and callers in the same coherent proposal. Active `invokes`, `depends_on`, and `adapts` edges must target active nodes. A historical edge uses `status: historical`.

Prospective registry validation runs before applying a proposal, including proposed target files. `graph` keeps recorded historical nodes available; `spell` refuses inactive definitions. A globally deactivated adoption also refuses `begin` and spell invocation. Inspect and recover context with the preserved documentation and read-only tools.

The bundle installer offers a separate reviewed `deactivate` operation for the adopted framework. Component retirement uses exact evolution proposals. Raw filesystem edits can bypass these conventions; the helper is bookkeeping, not a permission sandbox.

## Interrupted transactions

The helper uses a cooperative writer lock and journals under `.nyamagia/transactions/`. This supports local recovery; it is not a sandbox or protection against every external process.

If doctor reports an interrupted transaction, inspect its actual returned path:

```sh
python .agents/nyamagia/tools/nyamagia.py --repo . recover --journal .nyamagia/transactions/REPLACE.json
```

Read the recorded paths and before/after states. Without `--accept`, recover only inspects the journal and returns its current consent digest. After reviewing the restoration:

```sh
python .agents/nyamagia/tools/nyamagia.py --repo . recover --journal .nyamagia/transactions/REPLACE.json --accept REVIEWED_JOURNAL_DIGEST
python .agents/nyamagia/tools/nyamagia.py --repo . doctor
```

Recovery restores the recorded pre-transaction state; it does not replay a spell or undo a Git commit. It refuses incompatible external edits. Preserve those edits and resolve the difference rather than forcing restoration. If a lock remains, establish whether its writer is still active before handling it; the helper does not automatically break locks.

Keep the installed ignore rules: drafts, private pending payloads, state, and journals may contain sensitive context or before-images. These local records support continuity without turning every captured sentence into a new contract.

