---
id: SP-PROBALIA
kind: spell
maturity: seed
version: 0.1.0
---

# Probalia — write or extend tests following the repo's style (xUnit) and run them until green

**Etymology.** `Probalia` is built on Latin *probare* (to prove, to test): authoring the proofs that keep behavior honest. Authored Nyamagia ending `-ia`. No ancient spell or Classical inflection is claimed.

## Invocation and context

`probalia — write or extend tests following the repo's style (xUnit) and run them until green`. This conjuro wraps a **repo-specific capability**: its canonical form is local to this instance, not portable like the method conjuros, and it is usually invoked by [Ferralia](ferralia.md) as a step of an authorized task.

Write/extend tests imitating the repo's style and RUN them until green. Don't invent a new framework.

## When to use / when NOT
- USE: when adding/changing behavior that can be verified; when asked to "add tests".
- DON'T use: to reproduce a specific BUG (that's what `bug-reproducer` is for — red test first).

## Conventions of THIS repo (confirm with read_file before assuming)
- **xUnit** (`[Fact]`, `Assert.*`). Descriptive test names: `Method_Scenario_Result`.
- Test projects under `tests/`: `AngelNaira.IntegrationTests`, `AngelNaira.Pipeline.Tests`,
  `AngelNaira.Infrastructure.Tests`, `AngelNaira.Domain.Tests`.
- **Fixtures** (only in IntegrationTests, they need infra): `BrokerFixture` (Postgres+Docker), `SandboxFixture`
  (Docker), `QdrantFixture`. **PURE** tests (no infra) do NOT use a fixture — prefer them whenever you can.
- ⚠️ A test broken from before: `SelfModelAgentTests.cs` does NOT compile (Agents.Tests). That's why new
  fixture-less tests usually go to `tests/AngelNaira.IntegrationTests/CodeWorkspace/`. Don't "fix" it unless the task asks.

## Procedure
1. Find the matching test project and a SIMILAR test: `search`/`outline` over `tests/`. Read it
   (`read_file`) and imitate its structure (usings, fixture or not, naming, how it builds the subject).
2. Cover happy-path + at least one edge + one error case.
3. If the subject doesn't need infra, make the test PURE (build the object by hand, no fixture) — runs without Docker.
4. `write_file` the test.
5. RUN it: `run` `dotnet test <project.csproj> --filter "FullyQualifiedName~<Class>"` until green. If it fails,
   read the error and fix the test or the code.

## Verification
- `run`: `dotnet test tests/<Project>/<Project>.csproj --filter "FullyQualifiedName~<YourClass>"` → 0 errors.
- If you touched prod code, also run the related test class, not just the new one.

## Anti-patterns
- ❌ Not running the tests ("they should pass"). ALWAYS `run` until green.
- ❌ Adding a fixture-backed test (Docker/Postgres) when the subject can be tested pure.
- ❌ Trivial asserts (`Assert.NotNull` of something obvious) or tests that depend on execution order.
- ❌ Breaking the existing fixture pattern or duplicating setup the fixture already provides.

## Limits and closure

Probalia activates nothing and grants no permission; it prepares reviewable work. Being repo-specific, it does not travel in the agnostic cartridge, though it travels in the seed profile with the rest of the stack.

**Dependencies:** [bridge](../contracts/bridge.md), [grammar](../GRAMMAR.md), [Ferralia](ferralia.md).

**Origin (seed).** Converted 2026-12-01 from the `test-author` capability under RM-026, giving it a witchy name and etymology to make it a conjuro consistent with the others; the technical method is preserved.
