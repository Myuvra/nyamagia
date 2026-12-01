---
id: SP-METABOLIA
kind: spell
maturity: seed
version: 0.1.0
---

# Metabolia — change a schema and forge its EF Core migration

**Etymology.** `Metabolia` is built on Greek *metabolē* (μεταβολή, change,
transformation — the same root as *metabolism*): the ordered transformation of a
living body's matter over time, here the data model's shape. Authored Nyamagia
ending `-ia`. No ancient spell or Classical inflection is claimed.

## Invocation and context

`metabolia — <the schema change>`. Use it to change the schema and generate the EF
Core migration using the EXACT pattern of this repo (multiple DbContexts, each with
its own migration chain). This conjuro wraps a **repo-specific capability**: its
canonical form is local to this instance, not portable like the method conjuros, and
it is normally invoked by [Ferralia](ferralia.md) as a step of an authorized task.

## When to use / when not

- USE: add/change a column, table, index, or a read-model entity.
- DON'T use: for the aggregates' event store (that is Eventuous, not EF — see
  [Gregaria](gregaria.md)).

## Context (confirm with read_file)

- Separate EF contexts, each with ITS OWN migration chain and (sometimes) its own
  schema:
  - `ProjectionsDbContext` (general read-models) + its initializer (`MigrateAsync` as
    an IHostedService).
  - `CodeWorkspaceReadDbContext` — dedicated `codeworkspace` schema, with its own
    design-time factory; migrations in
    `src/AngelNaira.Infrastructure/Migrations/CodeWorkspace`.
- ⚠️ Versions PINNED on purpose: `Microsoft.CodeAnalysis.CSharp` 5.0.0 (required by
  EF). Do NOT change them.

## Procedure

1. Modify the entity(ies) + the config in the `OnModelCreating` of the correct
   DbContext (column mappings, indexes). For the code read-model:
   `src/AngelNaira.Infrastructure/CodeWorkspace/ReadModel/CodeWorkspaceReadEntities.cs`
   + `...ReadDbContext.cs`.
2. Generate the migration with the correct `--context` (PowerShell):
   `$env:POSTGRES_PASSWORD='dummy_for_migration_scaffold'; dotnet ef migrations add <Name> --project src/AngelNaira.Infrastructure --startup-project src/AngelNaira.Api --context <Context> --output-dir Migrations/<Folder>`
   (the design-time factory requires the dummy env; for the ws read-model the context
   is `CodeWorkspaceReadDbContext` and the folder is `Migrations/CodeWorkspace`).
3. `read_file` the generated migration (`Up()`/`Down()`): verify it does ONLY your
   change (AddColumn/CreateIndex, nullable where appropriate) and nothing weird.

## Verification

- `run`: clean `dotnet build`.
- The migration shows up under `Migrations/<Folder>` and its `Up()` reflects the
  change; `Down()` reverts it.

## Anti-patterns

- ❌ Wrong context (you mix in another DbContext's migration chain).
- ❌ `EnsureCreated` on an existing shared DB (creates nothing; use migrations).
- ❌ Touching the version pins (Roslyn 5.0.0) to "fix" the scaffolding.
- ❌ A NOT NULL column without a default on a table that has data (breaks the apply).

## Limits and closure

Metabolia activates nothing and grants no permission; it prepares a reviewable schema
change and its migration. Being repo-specific, it does not travel in the agnostic
cartridge, though it does travel in the seed profile with the rest of the stack.

**Dependencies:** [bridge](../contracts/bridge.md), [grammar](../GRAMMAR.md),
[Ferralia](ferralia.md).

**Origin (seed).** Converted 2026-12-01 from the `ef-migration` capability under
RM-026, giving it a witchy name and etymology to make it a conjuro consistent with
the others; the technical method is preserved unchanged.
