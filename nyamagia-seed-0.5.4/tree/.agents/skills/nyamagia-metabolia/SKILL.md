---
name: nyamagia-metabolia
description: "Change a schema and forge its EF Core migration using this repo's multi-context pattern (the conjuro Metabolia)."
triggers: [metabolia, migration, ef core, schema, dbcontext, database, column, table]
---

# Metabolia

When not already present and current in this context, read [the index](../../nyamagia/INDEX.md), [the bridge agreement](../../nyamagia/contracts/bridge.md), [the grammar](../../nyamagia/GRAMMAR.md), and [the canonical spell](../../nyamagia/spells/metabolia.md). Keep the etymology accessible; it does not need to be re-read on each repeated invocation. Reuse current context, and reload changed sources after a session or compaction.

Metabolia changes the data schema and generates the EF Core migration with the EXACT multi-context pattern of this repo. Confirm the DbContext and its own migration chain before editing; never touch the intentional version pins. Follow the spell's procedure, verify with a clean build, and report the generated migration with its `Up()`/`Down()`.

This adapter preserves the canonical contract without adding permissions or activating proposals. It wraps a repo-specific capability, usually invoked by Ferralia as a step; use available tools and the installed runtime according to its instructions, and state what could not be verified.
