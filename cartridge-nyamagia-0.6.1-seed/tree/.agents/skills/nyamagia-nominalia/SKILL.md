---
name: nyamagia-nominalia
description: "rename a symbol across the whole repo safely (find_references + apply_patch + verify) (the conjuro Nominalia)."
triggers: [nominalia, rename, change name, name refactor, refactor]
---

# Nominalia

When not already present and current in this context, read [the index](../../nyamagia/INDEX.md), [the bridge agreement](../../nyamagia/contracts/bridge.md), [the grammar](../../nyamagia/GRAMMAR.md), and [the canonical spell](../../nyamagia/spells/nominalia.md). Keep the etymology accessible; it does not need to be re-read on each repeated invocation. Reuse current context, and reload changed sources after a session or compaction.

Nominalia carries the repo-specific method of safe-rename. Follow the spell's procedure, verify as it says, and report the changed paths with evidence and what could not be verified.

This adapter preserves the canonical contract without adding permissions or activating proposals. It wraps a repo-specific capability, usually invoked by Ferralia as a step.
