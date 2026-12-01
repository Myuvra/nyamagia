---
id: SP-GREGARIA
kind: spell
maturity: seed
version: 0.1.0
---

# Gregaria — create a new event-sourced aggregate with this repo's EXACT pattern (Eventuous, static handlers with yield)

**Etymology.** `Gregaria` is built on Latin *grex / gregis* (flock; *ad-gregare*, to gather into one): the aggregate that gathers its events into a single body. Authored Nyamagia ending `-ia`. No ancient spell or Classical inflection is claimed.

## Invocation and context

`gregaria — create a new event-sourced aggregate with this repo's EXACT pattern (Eventuous, static handlers with yield)`. This conjuro wraps a **repo-specific capability**: its canonical form is local to this instance, not portable like the method conjuros, and it is usually invoked by [Ferralia](ferralia.md) as a step of an authorized task.

Create a new event-sourced aggregate by copying this repo's idiom EXACTLY. If you deviate from the pattern, the
analyzer **EVTC001** breaks the build.

## When to use / when NOT
- USE: when you add a domain entity with history/transitions (something that "proposes → approves →
  applies", or changes state with auditing).
- DON'T use: for read-models / projections (that's EF in `AngelNaira.Infrastructure`), nor for ephemeral state.

## Before writing — study a real aggregate
`read_file` of `src/AngelNaira.Domain/CodeWorkspace/Diff.cs` (the canonical example) and, if needed, `Snapshot.cs`
/ `Workspace.cs`. Copy its literal structure. Don't invent a new style.

## Procedure
1. Create `src/AngelNaira.Domain/<Area>/<X>.cs` with FOUR blocks, in this order:
   a. **Events** — `public static class <X>Events { public static class V1 { … } }`. Each event is a `record`
      with `[EventType("V1.<Name>")]`. Primitive fields (strings/ints); dates as ISO strings (`"O"`).
   b. **State** — `public record <X>State : State<<X>State>`. Props `{ get; init; }` with defaults. In the ctor,
      one handler per event: `On<<X>Events.V1.<Ev>>((s, e) => s with { … });`.
   c. **Commands** — one `record` per command (e.g. `Propose<X>`, `Approve<X>`).
   d. **CommandService** — `public sealed class <X>CommandService : CommandService<<X>State>`. In the ctor:
      `On<Cmd>().InState(ExpectedState.New|Existing).GetStream(cmd => Stream(cmd.Id)).Act(<StaticHandler>);`
2. **STATIC handlers with `yield return`** (NOT inline lambdas — that triggers EVTC001):
   `static IEnumerable<object> Propose(<Cmd> cmd) { …guards…; yield return new <X>Events.V1.<Ev>(…, Now, …); }`
   Those that read state: `static IEnumerable<object> Approve(<X>State state, object[] _, <Cmd> cmd) { … }`.
3. **Guards** with `throw new DomainException("…")` (validate non-empty ids, valid state transitions, relative
   paths if applicable). Look at the guards in `DiffCommandService`.
4. Helpers at the end: `static StreamName Stream(string id) => new($"<x>-{id}");` and `static string Now => DateTime.UtcNow.ToString("O");`.
5. **Register the CommandService in DI** where the others are registered (find it with `find_symbol DiffCommandService`
   or `search "AddSingleton<DiffCommandService>"`). The `[EventType]`s auto-register via `TypeMap.RegisterKnownEventTypes`.

## Verification
- `run`: `dotnet build` — MUST be clean. If **EVTC001** appears, you almost certainly put an inline lambda in the
  CommandService: move it to a static method with `yield`.
- If there are state tests in the style of `tests/AngelNaira.Domain.Tests`, add one (apply command → assert on the State).

## Anti-patterns
- ❌ Inline lambdas in the `CommandService` (breaks EVTC001). Always a static handler + `yield`.
- ❌ Forgetting `[EventType("V1.…")]` → the event isn't serialized/registered.
- ❌ Mutating the State (it's an immutable `record`: use `s with { … }`).
- ❌ Business logic in the State; it goes in the CommandService handlers (with `DomainException` guards).

## Limits and closure

Gregaria activates nothing and grants no permission; it prepares reviewable work. Being repo-specific, it does not travel in the agnostic cartridge, though it travels in the seed profile with the rest of the stack.

**Dependencies:** [bridge](../contracts/bridge.md), [grammar](../GRAMMAR.md), [Ferralia](ferralia.md).

**Origin (seed).** Converted 2026-12-01 from the `eventuous-aggregate` capability under RM-026, giving it a witchy name and etymology to make it a conjuro consistent with the others; the technical method is preserved.
