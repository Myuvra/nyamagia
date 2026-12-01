---
id: SP-NEXALIA
kind: spell
maturity: seed
version: 0.1.0
---

# Nexalia — bump a package version (NuGet/npm) and fix whatever breaks, respecting the intentional pins

**Etymology.** `Nexalia` is built on Latin *nexus* (binding, tie): lifting a dependency's binding without snapping the intentional pins. Authored Nyamagia ending `-ia`. No ancient spell or Classical inflection is claimed.

## Invocation and context

`nexalia — bump a package version (NuGet/npm) and fix whatever breaks, respecting the intentional pins`. This conjuro wraps a **repo-specific capability**: its canonical form is local to this instance, not portable like the method conjuros, and it is usually invoked by [Ferralia](ferralia.md) as a step of an authorized task.

Bump a package and fix the breaking-changes iterating until green. Careful: some versions are pinned ON PURPOSE.

## When to use / when NOT
- USE: update a specific dependency (or patch a vulnerability).
- DON'T use: "update everything" blindly — one package at a time, verifying.

## ⚠️ Intentional pins of THIS repo (do NOT break without understanding why)
- `Microsoft.CodeAnalysis.CSharp` **5.0.0** — pinned for EF (the migration scaffolding requires it).
- `Docker.DotNet.Enhanced` aligned with **Testcontainers** — de-aligning them breaks the sandbox tests.
- Before touching a version, `search` the package in the `.csproj` files and check for a comment explaining the pin.

## Procedure
1. Identify where it's declared: `search "<Package>"` in `*.csproj` (NuGet) or `package.json` (npm). Confirm
   it's not an intentional pin (above).
2. Bump the version (`apply_patch` in the `.csproj`/`package.json`).
3. Restore/install: `run` `dotnet restore` (or `npm install` in `frontSrc`).
4. `run` `dotnet build` (or `npm run build`). Read the breaking-changes and fix them iterating (one by one).
5. Run the affected tests until green.

## Verification
- `run`: build + related test suite green.
- The version change is ONLY in the requested package (you didn't drag in unrelated upgrades).

## Anti-patterns
- ❌ Bumping an intentional pin (Roslyn 5.0.0, Docker.DotNet.Enhanced/Testcontainers) without understanding the reason.
- ❌ Mixing the upgrade with unrelated refactors/changes (makes the diff unreviewable).
- ❌ Not running the tests afterwards ("it compiles, done").
- ❌ Updating several packages at once and not being able to isolate what broke.

## Limits and closure

Nexalia activates nothing and grants no permission; it prepares reviewable work. Being repo-specific, it does not travel in the agnostic cartridge, though it travels in the seed profile with the rest of the stack.

**Dependencies:** [bridge](../contracts/bridge.md), [grammar](../GRAMMAR.md), [Ferralia](ferralia.md).

**Origin (seed).** Converted 2026-12-01 from the `dependency-upgrade` capability under RM-026, giving it a witchy name and etymology to make it a conjuro consistent with the others; the technical method is preserved.
