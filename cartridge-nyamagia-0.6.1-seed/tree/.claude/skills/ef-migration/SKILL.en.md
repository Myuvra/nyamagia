---
name: ef-migration
description: "(alias) now the conjuro Metabolia — change a schema and generate the EF Core migration using this repo's multi-context pattern"
triggers: [migration, ef core, schema, dbcontext, database, column, table]
---

# ef-migration → Metabolia

This capability is now the conjuro **Metabolia**. Call it by that name; this file is
kept only so the old name and triggers still discover it.

- Canonical definition (method, etymology, anti-patterns): `.agents/nyamagia/spells/metabolia.md`.
- Conjuro adapter: `.agents/skills/nyamagia-metabolia/SKILL.md`.

**What it does.** Changes the schema and generates the EF Core migration using the exact
pattern of this repo (multiple DbContexts, each with its own migration chain). The full
procedure, context and anti-patterns live in the spell.
