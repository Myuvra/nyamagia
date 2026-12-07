---
id: SP-PORTALIA
kind: spell
maturity: seed
version: 0.1.0
---

# Portalia — add a new REST endpoint following this repo's controller conventions

**Etymology.** `Portalia` is built on Latin *porta* (gate, door): the HTTP door opened into the application. Authored Nyamagia ending `-ia`. No ancient spell or Classical inflection is claimed.

## Invocation and context

`portalia — add a new REST endpoint following this repo's controller conventions`. This conjuro wraps a **repo-specific capability**: its canonical form is local to this instance, not portable like the method conjuros, and it is usually invoked by [Ferralia](ferralia.md) as a step of an authorized task.

Add a REST endpoint by copying the conventions of the existing controllers. Don't invent a new error or DI pattern.

## When to use / when NOT
- USE: expose a new operation over HTTP.
- DON'T use: business logic (that goes in a service of `AngelNaira.Pipeline`/`AngelNaira.Infrastructure`; the controller
  only orchestrates and translates to HTTP).

## Before writing — study a real controller
`read_file` of `src/AngelNaira.Api/Controllers/CodeExecutionController.cs` (or `CodeWorkspaceController.cs`). Copy:
- `[ApiController]` + `[Route("api/…")]`;
- **DI via primary-constructor** (services as class parameters);
- `async Task<IActionResult>` actions with `CancellationToken ct`;
- error handling: validate the body (→ `BadRequest`), `catch (InvalidOperationException) → UnprocessableEntity`,
  `catch (Exception) → StatusCode(500, …)` + log;
- the request/response `record`s at the END of the file.

## Procedure
1. Add the action to the appropriate controller (or create a new one from the same mold).
2. Validate the body and return the appropriate error. Always propagate `ct`.
3. If you need a new service, register it in DI where the others go (`search "AddSingleton"` in
   the correct project's `DependencyInjection.cs`).
4. Define the request/response `record`s at the end of the file (camelCase in the response comes from the global config).
5. Add a test for the endpoint (see `test-author`).

## Verification
- `run`: clean `dotnet build` + the endpoint test green.
- The route follows the controller prefix and the response shape matches what the front (TS) expects.

## Anti-patterns
- ❌ Not validating the body / not propagating `ct`.
- ❌ An error pattern different from the repo's (raw exception, 200 with an error inside).
- ❌ Putting business logic in the controller.
- ❌ LONG synchronous runs in the request (nginx cuts off at ~1800s → 504): for that, the fire-and-forget pattern
   with `CodeRunManager` (see how `CodeExecutionController` does it).

## Limits and closure

Portalia activates nothing and grants no permission; it prepares reviewable work. Being repo-specific, it does not travel in the agnostic cartridge, though it travels in the seed profile with the rest of the stack.

**Dependencies:** [bridge](../contracts/bridge.md), [grammar](../GRAMMAR.md), [Ferralia](ferralia.md).

**Origin (seed).** Converted 2026-12-01 from the `aspnet-endpoint` capability under RM-026, giving it a witchy name and etymology to make it a conjuro consistent with the others; the technical method is preserved.
