---
id: SP-ESCLUSIA
kind: spell
maturity: seed
version: 0.1.0
---

# Esclusia — show everything dammed up waiting for the human (the lock gate)

**Etymology.** Coined on Spanish *esclusa* (a canal lock or sluice gate, from Late
Latin *exclusa*, "shut off"), with the authored Nyamagia ending `-ia`. A lock is
where traffic queues until someone opens the gate: Esclusia shows the work that
sits waiting because the human is the one who must act. No ancient spell or
Classical inflection is claimed.

## Invocation and context

`esclusia` — with no argument, or `esclusia — <scope, e.g. a roadmap id>`.

Invoke it to see, in one place, everything where the human is the blocker: work
that cannot advance until she tests, verifies, decides or un-pauses. It answers
"¿en qué soy yo el cuello de botella?".

## Procedure

1. **Run the scanner** (`.agents/nyamagia/tools/esclusia.py --repo .`), read-only,
   which reports three repo-legible sources:
   - **A. Manual/host verification pending** — open roadmap tasks with unchecked
     acceptance criteria and a verification only the human can run (Docker, pwsh,
     the real app), each with its exact verification command.
   - **B. Frozen roadmaps** — `blocked` (hard) or `paused` (deprioritised;
     un-pausing is the human's call), with each one's next gate.
   - **C. Proposals awaiting a decision** — the `pending` ready queue.
2. **Add the open decisions from the conversation.** Go-aheads, approvals and
   choices left to the human in chat are not in the repo; the agent lists them from
   the live context under section D, each stated as a single decision.
3. **Present, do not act.** Esclusia reports; it never runs the pending
   verification, un-pauses a roadmap, applies a proposal or answers a decision on
   the human's behalf. Order by what blocks the most and keep each item's exact
   next action visible.

## Boundaries, output, and closure

Read-only and proposal-free: the scanner makes no Git writes, calls no LLM and
touches no state. A heuristic list is a prompt for the human, not proof that an
item is truly hers to unblock; she decides. The verification commands shown are
copied from the task, not validated here. "Nothing is blocked on you" is a valid,
good outcome.

**Dependencies:** [Revelia](revelia.md) (clarify an ambiguous blocker),
[Mnemosia](mnemosia.md) (carry an unresolved blocker across a handoff),
[Vincularia](vincularia.md) (make authority over a blocker legible).

**Naming reference:** [Etymological sources](../ETYMOLOGY.md).
