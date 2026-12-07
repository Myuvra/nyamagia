# Deliberative delivery

Owner: the adopted orchestrator. Perspectives: cartographer, architect, reviewer, implementer, archivist and boundary reviewer as needed. Apply the [bridge](../contracts/bridge.md) and [language rule](../INDEX.md). This workflow carries the user's illustrated process into a concrete sequence.

1. **Initial ticket.** Preserve the human's request and sources, including screenshots. Separate observations, interpretations, assumptions and open questions. Use Revelia.
2. **Perspective checkpoint.** Before asking the human, decide whether the doubt can be reduced through repository evidence or materially different role perspectives. If so, run one bounded [`revelia consejo`](../spells/revelia.md#variante-consejo): select only relevant active roles by default, or every active role when the human requested `consejo pleno`. Record each role's observations, inference or risk, recommendation and decision owner. A role may report no material observation. Synthesize without voting and state whether actual subagents or sequential passes contributed.
3. **Decision checkpoint.** Inspect code/docs and the perspective checkpoint before asking questions they can answer. Continue under existing authority when the evidence resolves the doubt. Ask the human only about a material product preference, affected will, conflicting accepted agreement, unavailable evidence or new authority. Ask the smallest question that unlocks the next safe step; silence is not a decision.
4. **Ticket v2.** Incorporate answers into a clear, actionable ticket. State acceptance criteria, exclusions, constraints and unresolved dependencies. Do not fabricate Jira access; prepare a local draft unless an authorized integration is available.
5. **Macro exploration.** Read only the relevant system paths and documentation. Store a compact map of sources, current behavior, uncertainties and decision owners.
6. **Recipe.** Tramestra defines affected files, proposed transformations, before/after code when useful, reasons and validation. Use a roadmap for work that benefits from task sequencing. Small fixes may use a short inline recipe.
7. **Recipe review.** Specularia tests the recipe against requirements, code evidence and previous review lessons. Record each finding as accepted, rejected-with-reason or deferred. Human review history is evidence, not an unquestionable oracle.
8. **Revise.** Make targeted changes and rerun the checks that resolve concrete risk. After three review rounds by default, unresolved disagreement or no new evidence becomes a visible decision; it does not become an endless loop or silent acceptance.
9. **Implementation.** Ferralia performs the authorized changes. Use small coherent commits when local commits are authorized. Preserve unrelated work. Record verification commands and results. Repeat implementation review with Specularia as warranted by risk.
10. **Human code review.** Present the concrete result, exact paths, summaries, important diffs and remaining tradeoffs. A missing review remains missing; never impersonate the human or infer approval from an agent's confidence.
11. **QA.** Follow the task's acceptance checks: automated, manual or mixed. Distinguish observed results from expected results. Report unavailable environments.
12. **Reconciliation and closure.** Concordia compares results/effects, realemas and documentation. Sigilia closes the roadmap only when its lifecycle gates are satisfied. Germinia performs one bounded harvest after closure.

## Review memory

Keep a short local note of issue, relevant evidence, decision, reason, scope and supersession condition. Reuse only entries whose context still applies. Do not repeat a rejected finding without new evidence. Independent agents can share a blind spot; their agreement is not proof.

## Concrete artifacts

Use the optional [ticket](../templates/ticket.md), [recipe](../templates/recipe.md), [review](../templates/review.md) and [work-unit notes](../templates/work-unit-notes.json). They are starting shapes, not mandatory bureaucracy. A template may be shortened when all material decisions remain visible; changing its durable rule goes through a proposal.

Read-only work can close with a concise result and evidence. Changed work uses a baseline and full-path report when practical. If the task was already underway before a snapshot, state that limitation and inspect the original diff; do not claim complete authorship.
