# Concordia: results, meaning and evidence

At the end of a work unit, triangulate:

1. **Actual result:** code and file deltas, executed checks, runtime observations and external effects. Use a pre-work snapshot when possible. Include preexisting edits and attribution uncertainty.
2. **Represented intention:** relevant realemas, acceptance criteria, affected people, business meaning and who could accept or refuse each consequential change.
3. **Documented agreement:** current contracts, descriptive docs, templates, roadmap decisions and actual authority granted.

For each material discrepancy choose a justified action:

| Finding | Action |
| --- | --- |
| Implementation violates an accepted requirement | Repair within authorization; otherwise pause that part and ask for the material decision |
| Description is stale but behavior is accepted | Update descriptive documentation and show the path/summary |
| Realema, workflow, template or permission needs revision | Create a pending proposal with evidence and consequences |
| Evidence is insufficient or stakeholders conflict | Keep the uncertainty explicit and identify the next decision |
| No meaningful discrepancy | Record that conclusion with its limited scope; add no new abstraction |

Never rewrite the intended behavior to retroactively excuse an error or unapproved effect. A status such as `fresh` in a tool is metadata, not semantic validation. When that integration is selected, Roadmap Kit's drift/check results supplement this judgment; they cannot replace it.

## When the agreement and workspace have already diverged

Use the same deliberative pattern as [reception](adoption.md). Keep three versions distinct: the recoverable accepted agreement, the observed workspace and the proposed outcome. Preserve existing work and provenance uncertainty. A pending repair can be prepared even when the integrity baseline reports drift; creating it does not accept that drift.

The local runtime's `reconcile --spec ...` route captures those states for review. Other adapters must show the evidence they can actually provide. A prior version that cannot be recovered remains a limitation. Resolve only the reviewed scope, and refresh the proposal if its bases change. Record the recipient's assessment, the human's decision and any remaining disagreement separately.

## Bounded recursion

An outward-facing work unit may contain nested spells. Reconcile their combined result once, then add a pass only for new evidence, a changed result or a resolved decision. Do not re-enter because Concordia wrote its own report. Limit automated review attempts; unresolved decisions can close as `completed-with-pending` when they do not block acceptance. Blocking uncertainty closes as `blocked`.

After an applied contract change, run [template reconciliation](template-reconciliation.md). After a roadmap closes, run [harvest](harvest.md). These create optional learning proposals; they are not reasons to reopen a finished roadmap unless evidence shows its acceptance criteria were not met.

If a spell applied a contract change, run [Postura al cierre](postura-al-cierre.md) after writing the «Si fuera humana» reflection and before recommending the next task. Carry its conclusion into the shared closeout.

## Result

Present full repository-relative paths, what changed and why, verification evidence, realemas considered, external effects and pending decisions. Use [runtime reports](../tools/README.md) to check structural completeness. A human-readable summary remains necessary; a hash cannot explain a consequence.
