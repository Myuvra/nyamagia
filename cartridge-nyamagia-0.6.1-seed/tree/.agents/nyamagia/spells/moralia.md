---
id: SP-MORALIA
kind: spell
maturity: seed
version: 0.1.0
---

# Moralia — study a repo and write down its conventions (.kerberos/skills) so the rest of the swarm follows them

**Etymology.** `Moralia` is built on Latin *mores* (customs, ways): reading and writing down a repo's customs (it also echoes Plutarch's *Moralia*). Authored Nyamagia ending `-ia`. No ancient spell or Classical inflection is claimed.

## Invocation and context

`moralia — study a repo and write down its conventions (.kerberos/skills) so the rest of the swarm follows them`. This conjuro wraps a **repo-specific capability**: its canonical form is local to this instance, not portable like the method conjuros, and it is usually invoked by [Ferralia](ferralia.md) as a step of an authorized task.

Study the target repo and infer its REAL conventions; write them down as a playbook so the rest of the swarm
doesn't reinvent them. Everything you assert must be backed by a real file.

## When to use / when NOT
- USE: the first time the swarm works on a new repo, or when a `.kerberos/skills/*-conventions` is missing.
- DON'T use: if an up-to-date one already exists (improve it surgically instead of rewriting).

## Procedure
1. **Structure**: `list_files` (recursive) to map projects/folders. How are the layers split (Domain/
   Infrastructure/Api/…)? Where do tests, migrations, config live?
2. **Naming**: `outline`/`find_symbol` over representative files → convention for classes, files, methods.
3. **Tests**: find the test project(s); `read_file` 1-2 → framework (xUnit?), fixtures, `[Fact]` naming,
   pure vs infra-backed.
4. **Recurring patterns**: `search` for key idioms (DI, error handling, async, event-sourcing, EF). Note the
   ones that repeat, with an example-file for each.
5. **Formatting/tooling**: EOL, usings style, comment language, build/test commands.
6. Write `.kerberos/skills/<repo>-conventions/SKILL.md` (contract format — see `skill-author`): concise,
   actionable, EACH rule citing a real file as the example to imitate.

## Verification
- The doc cites REAL files as an example of each convention (not loose claims).
- A new agent could, just by reading it, write code that "looks like this repo's".

## Anti-patterns
- ❌ Inventing conventions the code doesn't follow: every rule is backed by a real file (verify with read_file).
- ❌ Generic "best practices" rules that apply to any repo — only what's SPECIFIC to this one adds value.
- ❌ A wall of text: prefer short rules + one example-path per rule.

## Limits and closure

Moralia activates nothing and grants no permission; it prepares reviewable work. Being repo-specific, it does not travel in the agnostic cartridge, though it travels in the seed profile with the rest of the stack.

**Dependencies:** [bridge](../contracts/bridge.md), [grammar](../GRAMMAR.md), [Ferralia](ferralia.md).

**Origin (seed).** Converted 2026-12-01 from the `conventions-extractor` capability under RM-026, giving it a witchy name and etymology to make it a conjuro consistent with the others; the technical method is preserved.
