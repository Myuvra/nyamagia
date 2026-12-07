---
name: nyamagia-esclusia
description: "Show everything dammed up waiting for the human: open roadmap tasks needing manual/host verification, frozen roadmaps, and proposals awaiting a decision. Read-only; reports, does not act (the conjuro Esclusia)."
triggers: [esclusia, bloqueado, bloqueante, cuello de botella, pendiente, verificar, testear, blocker]
---

# Esclusia

When these sources are not already present and current in this context, read
[the index](../../nyamagia/INDEX.md), [the bridge](../../nyamagia/contracts/bridge.md),
[the grammar](../../nyamagia/GRAMMAR.md) and
[the canonical spell](../../nyamagia/spells/esclusia.md). Reuse current context;
reload changed sources.

## Show what is blocked on the human

1. Run the read-only scanner `.agents/nyamagia/tools/esclusia.py --repo .` and read
   its three repo-legible sources: (A) open roadmap tasks with unchecked acceptance
   criteria and a host/manual verification, (B) frozen roadmaps (`blocked`/`paused`),
   (C) proposals in the `pending` ready queue.
2. Add section D — open decisions left to the human in the conversation — from the
   live context; each stated as a single decision.
3. Present and order by what blocks the most. Keep each item's exact next action
   visible.

This adapter reports; it never runs the verification, un-pauses a roadmap, applies a
proposal or decides on the human's behalf. "Nothing is blocked on you" is a valid
outcome.
