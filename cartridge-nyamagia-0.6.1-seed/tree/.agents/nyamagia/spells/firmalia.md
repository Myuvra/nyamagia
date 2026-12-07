---
id: SP-FIRMALIA
kind: spell
maturity: seed
version: 0.1.0
---

# Firmalia — diagnose and stabilize an intermittent test (sometimes passes, sometimes fails)

**Etymology.** `Firmalia` is built on Latin *firmare* (to steady, make firm): steadying the test that wavers. Authored Nyamagia ending `-ia`. No ancient spell or Classical inflection is claimed.

## Invocation and context

`firmalia — diagnose and stabilize an intermittent test (sometimes passes, sometimes fails)`. This conjuro wraps a **repo-specific capability**: its canonical form is local to this instance, not portable like the method conjuros, and it is usually invoked by [Ferralia](ferralia.md) as a step of an authorized task.

A test that sometimes passes and sometimes fails: confirm the flakiness, find the REAL cause and fix it (don't hide it).

## When to use / when NOT
- USE: a test that fails non-deterministically.
- DON'T use: a test that fails ALWAYS (that's a real bug → `bug-reproducer`).

## Procedure
1. Confirm the flakiness: `run` the test several times in a loop, e.g.
   `for i in $(seq 1 10); do dotnet test <project.csproj> --filter "FullyQualifiedName~<Class>"; done`
   (or the equivalent). If it never fails, maybe it's not flaky.
2. Identify the cause (the 4 usual ones):
   - **Timing / async**: a missing `await`, assuming an order that isn't guaranteed.
   - **Ordering between tests**: shared state that survives across tests (static, singleton, file).
   - **Shared resources / contention**: parallel tests fighting over the same resource.
   - **Non-determinism**: `DateTime.Now`, `Random`, a dictionary/hash ordering.
3. Fix the cause: correct `await`; isolate state (per-test fixture, clean between tests); serialize the
   resource; inject a deterministic clock/seed.
   Real example from THIS repo: the Docker tests of `CodeWorkspace` contended for the daemon when running in
   parallel xUnit collections → the solution was a **non-parallel collection** for the Docker-based ones, leaving the
   pure ones in parallel. (Look for `[Collection` / `ICollectionFixture` with `search`.)
4. Run again in a loop to confirm it's stable.

## Verification
- `run` the test 10+ times: 0 failures.
- You didn't bump timeouts blindly nor drop in a `Task.Delay` as the "solution".

## Anti-patterns
- ❌ Bumping timeouts or dropping in a `Task.Delay(...)` to paper over a race (doesn't fix it, hides it).
- ❌ Disabling/`Skip`-ing the test.
- ❌ "Fixing" without first confirming it was flaky nor identifying the concrete cause.

## Limits and closure

Firmalia activates nothing and grants no permission; it prepares reviewable work. Being repo-specific, it does not travel in the agnostic cartridge, though it travels in the seed profile with the rest of the stack.

**Dependencies:** [bridge](../contracts/bridge.md), [grammar](../GRAMMAR.md), [Ferralia](ferralia.md).

**Origin (seed).** Converted 2026-12-01 from the `flaky-test-stabilizer` capability under RM-026, giving it a witchy name and etymology to make it a conjuro consistent with the others; the technical method is preserved.
