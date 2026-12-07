---
id: SP-MATRICIA
kind: spell
maturity: seed
version: 0.1.0
---

# Matricia — create or edit OTHER skills in the contract format (the meta-skill that bootstraps the catalog)

**Etymology.** `Matricia` is built on Latin *matrix* (womb, mold): the mold that shapes other skills. Authored Nyamagia ending `-ia`. No ancient spell or Classical inflection is claimed.

## Invocation and context

`matricia — create or edit OTHER skills in the contract format (the meta-skill that bootstraps the catalog)`. This conjuro wraps a **repo-specific capability**: its canonical form is local to this instance, not portable like the method conjuros, and it is usually invoked by [Ferralia](ferralia.md) as a step of an authorized task.

Create or edit a skill (reusable playbook) in the exact contract format. A skill is packaged KNOWLEDGE
for an LLM agent, not code.

## When to use / when NOT
- USE: when you discover a repeatable procedure specific to this repo worth codifying once (so the swarm
  doesn't reinvent it badly), or when asked to improve/create a skill.
- DON'T use: for generic programming knowledge any model already knows. A skill is worth what is SPECIFIC to
  this repo.

## Where it's written
In the repo you're editing: `.kerberos/skills/<name>/SKILL.md`. That's the per-workspace source the
catalog loads (and which overrides the built-ins with the same name). Write it in the deploy language.

## Contract format (EXACT)
```
---
name: <kebab-case>
description: <ONE line: when to use the skill — the agent reads it to DECIDE whether to load it>
triggers: [keywords, that, match, the, task]
tools: [<tools of the loop it uses: read_file, search, apply_patch, run, …>]
---
# <Title>
## When to use / when NOT
## Procedure   (imperative steps, with the EXACT tool in each step)
## Verification (`run` commands that confirm the result)
## Anti-patterns (typical mistakes of this repo's idiom to avoid)
```

## Procedure
1. Look at the contract above and study 1-2 existing example skills: `list_skills` and `use_skill <name>`
   (e.g. `eventuous-aggregate` or `test-author`) to copy the tone and level of detail.
2. STUDY the target repo (`read_file`/`list_files`/`search`) so the playbook is CONCRETE: real paths,
   real commands, example-files to imitate. No theory, no assumptions.
3. `write_file` at `.kerberos/skills/<name>/SKILL.md`.
4. Validate: the frontmatter parses (block `---` … `---`), `description` says WHEN to use it (not what it is), and
   `triggers` are specific (not generic like "code").

## Verification
- The file exists at `.kerberos/skills/<name>/SKILL.md` with valid frontmatter.
- `description` + `triggers` help DECIDE when to load it (not vague).
- The body cites REAL files/commands from the repo.

## Anti-patterns
- ❌ Vague or theoretical skills ("understand the code", "follow best practices").
- ❌ A body written for a human instead of an agent (long explanations instead of steps with tools).
- ❌ A `description` that describes WHAT it is instead of WHEN to use it.
- ❌ Inventing conventions the repo doesn't follow — every claim is backed by a real file.

## Limits and closure

Matricia activates nothing and grants no permission; it prepares reviewable work. Being repo-specific, it does not travel in the agnostic cartridge, though it travels in the seed profile with the rest of the stack.

**Dependencies:** [bridge](../contracts/bridge.md), [grammar](../GRAMMAR.md), [Ferralia](ferralia.md).

**Origin (seed).** Converted 2026-12-01 from the `skill-author` capability under RM-026, giving it a witchy name and etymology to make it a conjuro consistent with the others; the technical method is preserved.
