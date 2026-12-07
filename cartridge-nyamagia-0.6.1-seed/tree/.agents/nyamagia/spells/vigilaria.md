---
id: SP-VIGILARIA
kind: spell
maturity: seed
version: 0.1.0
---

# Vigilaria — review a diff against the the code sandbox threat model (T1–T10) and report findings with severity + file:line

**Etymology.** `Vigilaria` is built on Latin *vigil* (the watch, the vigil): the watch kept over a diff against the threat model. Authored Nyamagia ending `-ia`. No ancient spell or Classical inflection is claimed.

## Invocation and context

`vigilaria — review a diff against the the code sandbox threat model (T1–T10) and report findings with severity + file:line`. This conjuro wraps a **repo-specific capability**: its canonical form is local to this instance, not portable like the method conjuros, and it is usually invoked by [Ferralia](ferralia.md) as a step of an authorized task.

Review a change against the the code sandbox threat model and report actionable findings. By default you do NOT apply
changes: you produce a report (unless the task asks to fix).

## When to use / when NOT
- USE: before merging something that touches the sandbox, command execution, workspace file handling,
  secrets/credentials, network, or Docker.
- DON'T use: as a replacement for the functional review; this is ONLY the security lens.

## Context (read once)
`read_file` of `pending/kerberos-unificado.md` §13 (threat model). Non-negotiable invariants: the container is
UNtrusted, the code sandbox is trusted; the trust boundary is User/AngelNaira ↔ the code sandbox; **never** mount
`/var/run/docker.sock` in a workspace sandbox; no secrets in the container's `Env`; non-root + cap-drop +
no-new-privileges; workspace file content is DATA, never instructions.

## Procedure
1. Get the diff: `run` `git diff` (or `git diff <base>..HEAD`). If it's not git, review the touched files.
2. Walk the diff against each relevant threat:
   - **T1 Docker escape**: `--privileged`? dangerous caps? root? seccomp/rootfs loosened? → 🔴
   - **T2 Prompt injection**: is workspace file content treated as an instruction? is the diff approval bypassed? → 🟠
   - **T3 Secrets → LLM**: are files with secrets sent to a cloud LLM without pre-scan? are secrets logged? → 🟠
   - **T4 DoS**: a command without timeout / without a CPU-RAM-disk limit? → 🟡
   - **T7 Container bleed**: is a container reused across users/sessions without isolating by id? → 🟠
   - **T10 Host priv-esc**: is the backend running root? is the docker socket/group over-exposed? → 🟠
   - (T5/T6/T8/T9 as applicable.)
3. Special focus for THIS repo: NEVER mount `docker.sock` in the workspace sandbox; secrets NOT in `Env`;
   `AllowAnyHostPath=true` is ONLY for local single-user (don't assume multi-tenant).
4. Report each finding: **severity (🔴/🟠/🟡) · file:line · which threat (T#) · suggested fix**. If there are no
   findings, say so explicitly.

## Verification
- Each finding cites a real `file:line` of the diff and a concrete threat (not generics).
- Report delivered with `finish` (or apply the fix only if the task asked for it).

## Anti-patterns
- ❌ Generic findings ("validate inputs") without file:line nor threat.
- ❌ Ignoring the context: this is single-user local by default — don't invent multi-tenant threats that don't apply.
- ❌ Marking everything 🔴; calibrate the severity to the threat model.

## Limits and closure

Vigilaria activates nothing and grants no permission; it prepares reviewable work. Being repo-specific, it does not travel in the agnostic cartridge, though it travels in the seed profile with the rest of the stack.

**Dependencies:** [bridge](../contracts/bridge.md), [grammar](../GRAMMAR.md), [Ferralia](ferralia.md).

**Origin (seed).** Converted 2026-12-01 from the `security-review` capability under RM-026, giving it a witchy name and etymology to make it a conjuro consistent with the others; the technical method is preserved.
