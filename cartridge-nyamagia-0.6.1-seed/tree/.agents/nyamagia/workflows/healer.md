# Healer — restore an aligned, reviewable baseline

**Name and etymology.** `Healer` is the English *heal* (Old English *hǣlan*, to make
whole), as an agent-noun chosen by the human with a wink. It is an honest name for this
workflow's effect: it restores wholeness between what the integrity check accepts
and what the workspace actually holds. It does **not** overclaim: the `doctor`
command only *diagnoses*; Healer is the flow that drives a diagnosed divergence to a
repaired, human-authorized state by composing existing pieces. It writes nothing on
its own.

## When to use

When [`doctor`](../tools/README.md) reports `ok: false` with drift —
"Unaccepted changes to active contracts" — or an interrupted transaction, and you
want to return the baseline to `ok: true` without hiding what diverged.

## The loop

1. **Diagnose.** Run `nyamagia.py doctor`. Read `contract_changes` (accepted vs
   current) and any `interrupted_transactions`. Diagnosis only; it changes nothing.
2. **Distinguish** (per [reconciliation](reconciliation.md)): is each drifted file
   an *accepted-but-stale baseline* (the observed bytes are the intended reality) or
   an *implementation deviation* (the file drifted by mistake)? Keep the recoverable
   accepted version, the observed workspace and the proposed outcome distinct.
3. **Propose the repair, do not rebaseline.** Use `reconcile --spec`: for a stale
   baseline, propose accepting the observed bytes unchanged; for a mistaken drift,
   propose the content fix. Never edit accepted hashes to disguise drift.
4. **Authorize and apply.** Show the exact proposal and its consent digest. Only on
   the human's explicit authorization of that content, run `apply` following
   [evolution](../contracts/evolution.md), recording `--by` and `--evidence`.
5. **Verify whole.** Re-run `doctor`. Healer closes only when it reports `ok: true`
   with no `unresolved_drift`, or when an unresolved part is named and handed to a
   decision. Report every path, before/after state and the receipt.

## Limits and closure

Healer is an orchestration, not a new capability: it invokes the `doctor` check, the
reconciliation workflow and an authorized `apply`. It cannot heal by itself, cannot
rebaseline silently, and never infers authorization from silence. An interrupted
transaction is handled with `recover`, not by forcing restoration over incompatible
edits. A partial resolution leaves the remaining drift visible, not hidden.

**Dependencies:** [reconciliation](reconciliation.md),
[evolution](../contracts/evolution.md), the [runtime helper](../tools/README.md)
(`doctor`, `reconcile`, `apply`, `recover`), [Guardiana](../roles/guardiana.md).

**Origin (observed).** First executed 2026-11-30: `doctor` reported drift on
`docs/architecture/nyamagia-conjuros.md` and the RM-006 README; reconciliation
proposal `P-5d98e4670c714be7` accepted the observed committed bytes; `apply` left
`doctor` at `ok: true`. That episode is this workflow's observed maturity.
