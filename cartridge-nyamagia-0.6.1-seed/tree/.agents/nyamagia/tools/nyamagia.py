#!/usr/bin/env python3
"""Local Nyamagia bookkeeping. Does not call an LLM, run spells, or write to Git."""
from __future__ import annotations

import argparse
import base64
import copy
import difflib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import uuid

sys.dont_write_bytecode = True
from core import (CONTROL, ROOT, STATE, VERSION, NyamagiaError, canonical, digest,
                  ensure_repo, file_hash, git, is_protected, json_bytes, now,
                  open_transactions, optional_bytes, protected_hashes, read_json,
                  recover, relative, safe_path, transaction, writer_lock, scope_bytes,
                  validate_scope, is_owned_normative)

ACCEPTED = f"{STATE}/accepted.json"
REGISTRY = f"{ROOT}/registry.json"
ID_RE = re.compile(r"[A-Za-z][A-Za-z0-9_-]{0,95}\Z")
RELATIONS = {"governs", "reads", "invokes", "depends_on", "proposes", "implements",
             "documents", "reconciles", "represents", "paired_with", "reviews", "adapts",
             "evidences", "challenges", "authorizes", "supersedes"}
EXCLUDED = (f"{STATE}/", f"{ROOT}/pending/", f"{ROOT}/drafts/", f"{CONTROL}/")


def identifier(value):
    if not isinstance(value, str) or not ID_RE.fullmatch(value):
        raise NyamagiaError(f"Invalid identifier: {value!r}")
    return value


def nonempty(value, label):
    if not isinstance(value, str) or not value.strip():
        raise NyamagiaError(f"{label} must be a nonempty string.")
    return value.strip()


def baseline(repo):
    value = read_json(safe_path(repo, ACCEPTED))
    schema = value.get("schema")
    if schema not in ("nyamagia.accepted/v1", "nyamagia.accepted/v2") or not isinstance(value.get("files"), dict):
        raise NyamagiaError("Invalid accepted baseline. Use reviewed adoption; do not reset hashes to hide drift.")
    for rel, sha in value["files"].items():
        relative(rel)
        if (schema.endswith("/v1") and not is_protected(rel)) or not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{64}", sha):
            raise NyamagiaError(f"Invalid accepted path or hash: {rel}")
    if schema.endswith("/v2"):
        validate_scope(value.get("scope"))
        if set(value["scope"]) != set(value["files"]) or set(value.get("contents", {})) != set(value["files"]):
            raise NyamagiaError("Accepted scope, hashes and recoverable contents must identify the same paths.")
        for rel, encoded in value["contents"].items():
            try:
                content = base64.b64decode(encoded, validate=True)
            except (ValueError, TypeError) as exc:
                raise NyamagiaError(f"Invalid accepted content: {rel}") from exc
            if digest(content) != value["files"][rel]:
                raise NyamagiaError(f"Accepted content does not match its hash: {rel}")
        if value.get("activation", "active") not in ("active", "inactive"):
            raise NyamagiaError("Unknown adoption activation state.")
        observed_context(repo, value)
        inactive = value.get("inactive_paths", [])
        if not isinstance(inactive, list) or set(inactive) & set(value["scope"]):
            raise NyamagiaError("Inactive paths must be separate from active enrolled scope.")
        for rel in inactive:
            relative(rel)
    return value


def observed_context(repo, accepted):
    values = accepted.get("observed", {})
    if not isinstance(values, dict):
        raise NyamagiaError("Observed context must map full paths to hashes.")
    for rel, sha in values.items():
        relative(rel)
        if sha is not None and (not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{64}", sha)):
            raise NyamagiaError(f"Invalid observed hash: {rel}")
    paths = set(values)
    paths.update(p for p, v in accepted.get("scope", {}).items() if v["mode"] == "block")
    return {rel: file_hash(repo, rel) for rel in sorted(paths)}


def policy_status(repo):
    accepted = baseline(repo)
    current = protected_hashes(repo, accepted)
    changed = [{"path": p, "accepted": accepted["files"].get(p), "current": current.get(p)}
               for p in sorted(set(accepted["files"]) | set(current))
               if accepted["files"].get(p) != current.get(p)]
    return accepted, current, changed


def require_clean_policy(repo):
    accepted, current, changes = policy_status(repo)
    if changes:
        raise NyamagiaError("Active contracts differ from the accepted baseline: " +
                            ", ".join(x["path"] for x in changes) +
                            ". Preserve the observed work and use reconcile --spec to propose accepted/observed/proposed states. Do not rebaseline silently.")
    return accepted, current


def require_active(accepted):
    if accepted.get("activation", "active") != "active":
        raise NyamagiaError("Nyamagia is inactive. Review a reactivation plan before invoking work.")


def registry(repo, overrides=None):
    overrides = overrides or {}
    raw = overrides[REGISTRY] if REGISTRY in overrides else optional_bytes(repo, REGISTRY)
    if raw is None:
        raise NyamagiaError("The active registry is missing.")
    data = json.loads(raw.decode("utf-8"))
    if data.get("schema") != "nyamagia.registry/v1":
        raise NyamagiaError("Unsupported registry schema.")
    nodes, edges = data.get("nodes"), data.get("edges")
    if not isinstance(nodes, list) or not isinstance(edges, list):
        raise NyamagiaError("Registry needs nodes and edges arrays.")
    indexed = {}
    states = {"pending", "active", "inactive", "withdrawn", "superseded"}
    for node in nodes:
        ident = identifier(node.get("id"))
        if ident in indexed:
            raise NyamagiaError(f"Duplicate registry identifier: {ident}")
        indexed[ident] = node
        nonempty(node.get("kind"), "node kind")
        nonempty(node.get("summary"), "node summary")
        path = relative(node.get("path"))
        status = node.get("status", "active")
        if status not in states:
            raise NyamagiaError(f"Invalid node lifecycle status: {ident}")
        present = overrides[path] is not None if path in overrides else safe_path(repo, path).is_file()
        if status == "active" and not present:
            raise NyamagiaError(f"Registry path missing: {path}")
        if status == "superseded" and not node.get("replacement"):
            raise NyamagiaError(f"Superseded node requires a replacement: {ident}")
    for node in nodes:
        seen, target = {node["id"]}, node.get("replacement")
        while target:
            if target not in indexed or target in seen:
                raise NyamagiaError(f"Unknown or cyclic replacement for {node['id']}")
            seen.add(target)
            target = indexed[target].get("replacement")
    for edge in edges:
        a, b = edge.get("from"), edge.get("to")
        if a not in indexed or b not in indexed or edge.get("relation") not in RELATIONS:
            raise NyamagiaError(f"Invalid registry edge: {edge}")
        if edge.get("status", "active") not in ("active", "historical"):
            raise NyamagiaError("Edge status must be active or historical.")
        if (edge.get("status", "active") == "active" and edge["relation"] in {"invokes", "depends_on", "adapts"}
                and indexed[a].get("status", "active") == "active" and indexed[b].get("status", "active") != "active"):
            raise NyamagiaError(f"Active dependency targets an inactive node: {a} -> {b}")
    return data


def read_spell(repo, name):
    identifier(name)
    require_active(baseline(repo))
    path = f"{ROOT}/spells/{name.lower()}.md"
    matching = [n for n in registry(repo)["nodes"] if n["kind"] == "spell" and n["path"] == path]
    if len(matching) != 1 or matching[0].get("status", "active") != "active":
        raise NyamagiaError(f"Unknown or inactive spell: {name}")
    return safe_path(repo, path).read_text(encoding="utf-8")


def doctor(repo):
    issues = []
    warnings = []
    contract_changes = []
    try:
        accepted, _, contract_changes = policy_status(repo)
        current_context = observed_context(repo, accepted)
        for path, sha in accepted.get("observed", {}).items():
            if current_context[path] != sha:
                warnings.append({"path": path, "summary": "Observed external context changed; review relevance without claiming ownership."})
        if accepted["schema"].endswith("/v1"):
            warnings.append({"summary": "Legacy v1 scope remains in force. Reviewed adoption is required to migrate it."})
        if accepted.get("activation") == "inactive":
            warnings.append({"summary": "Nyamagia is inactive; history remains inspectable."})
        if contract_changes:
            issues.append("Unaccepted changes to active contracts.")
    except NyamagiaError as exc:
        issues.append(str(exc))
    node_count = edge_count = 0
    try:
        reg = registry(repo)
        node_count, edge_count = len(reg["nodes"]), len(reg["edges"])
    except NyamagiaError as exc:
        issues.append(str(exc))
    try:
        prefs = read_json(safe_path(repo, f"{ROOT}/preferences.json"))
        if not prefs.get("languages", {}).get("contracts") or not prefs.get("languages", {}).get("narrative"):
            issues.append("Missing language preferences.")
    except NyamagiaError as exc:
        issues.append(str(exc))
    pending = open_transactions(repo)
    if pending:
        issues.append("Interrupted transactions require inspection and recovery.")
    if safe_path(repo, f"{CONTROL}/write.lock").exists():
        issues.append("A writer lock exists; check the owning process before recovery.")
    return {"schema": "nyamagia.doctor/v1", "version": VERSION, "ok": not issues,
            "issues": issues, "warnings": warnings, "contract_changes": contract_changes,
            "registry_nodes": node_count, "registry_edges": edge_count,
            "interrupted_transactions": pending,
            "limits": "Structural integrity only; no claim of semantic truth, human authentication, or host enforcement."}


def graph(repo, focus=None, depth=1):
    reg = registry(repo)
    if not focus:
        return reg
    identifier(focus)
    ids = {n["id"] for n in reg["nodes"]}
    if focus not in ids:
        raise NyamagiaError(f"Unknown graph node: {focus}")
    selected = {focus}
    for _ in range(depth):
        expanded = set(selected)
        for e in reg["edges"]:
            if e["from"] in selected or e["to"] in selected:
                expanded.update((e["from"], e["to"]))
        selected = expanded
    return {**reg, "nodes": [n for n in reg["nodes"] if n["id"] in selected],
            "edges": [e for e in reg["edges"] if {e["from"], e["to"]} <= selected]}


def mermaid(reg):
    # Render only controlled identifiers/kinds, not potentially executable Markdown.
    names = {n["id"]: f"n{i}" for i, n in enumerate(reg["nodes"])}
    lines = ["flowchart TD"]
    for node in reg["nodes"]:
        label = re.sub(r"[^A-Za-z0-9 _-]", "", node["id"] + " / " + node["kind"])
        lines.append(f'  {names[node["id"]]}["{label}"]')
    for edge in reg["edges"]:
        lines.append(f'  {names[edge["from"]]} -->|{edge["relation"]}| {names[edge["to"]]}')
    return "\n".join(lines)


def worktree(repo):
    """Tracked and non-ignored untracked files. Capture existing edits as the base."""
    raw = git(repo, "ls-files", "-z", "--cached", "--others", "--exclude-standard", binary=True)
    paths = {os.fsdecode(p) for p in raw.split(b"\0") if p}
    staged = git(repo, "ls-files", "--stage", "-z", binary=True)
    gitlinks = {}
    for entry in staged.split(b"\0"):
        if entry:
            metadata, name = entry.split(b"\t", 1)
            mode, sha, _ = metadata.split(b" ")
            if mode == b"160000":
                gitlinks[os.fsdecode(name)] = sha.decode("ascii")
    # Include protected files even when ignored, so changes cannot vanish from reports.
    paths.update(protected_hashes(repo))
    result = {}
    for rel in sorted(paths):
        relative(rel)
        if rel.startswith(EXCLUDED) or "__pycache__" in Path(rel).parts or rel.endswith((".pyc", ".pyo")):
            continue
        p = Path(repo) / rel
        safe_path(repo, (Path(rel).parent / "nyamagia-parent-check").as_posix())
        if rel in gitlinks and not p.is_symlink():
            initialized, checked_out = False, None
            if p.is_dir():
                top = subprocess.run(["git", "-C", str(p), "rev-parse", "--show-toplevel"], capture_output=True, text=True)
                if not top.returncode and Path(top.stdout.strip()).resolve() == p.resolve():
                    sub = subprocess.run(["git", "-C", str(p), "rev-parse", "HEAD"], capture_output=True, text=True)
                    if not sub.returncode:
                        initialized, checked_out = True, sub.stdout.strip()
            value = {"index": gitlinks[rel], "head": checked_out, "initialized": initialized}
            result[rel] = {"sha256": digest(canonical(value)), "kind": "gitlink", "mode": 0, **value}
        elif p.is_symlink():
            # Read the link text only; never follow it outside the workspace.
            parent_check = (Path(rel).parent / "nyamagia-parent-check").as_posix()
            safe_path(repo, parent_check)
            data = b"symlink\0" + os.fsencode(os.readlink(p))
            result[rel] = {"sha256": digest(data), "kind": "symlink", "mode": stat.S_IMODE(p.lstat().st_mode)}
        elif p.is_dir():
            raise NyamagiaError(f"Tracked file became a directory: {rel}")
        else:
            p = safe_path(repo, rel)
            if p.exists():
                result[rel] = {"sha256": digest(p.read_bytes()), "kind": "file", "mode": stat.S_IMODE(p.stat().st_mode)}
    return result


def head(repo):
    r = subprocess.run(["git", "-C", str(repo), "rev-parse", "--verify", "HEAD"], capture_output=True, text=True)
    return r.stdout.strip() if not r.returncode else None


def begin(repo, label, intent, realemas):
    accepted, policy = require_clean_policy(repo)
    require_active(accepted)
    identifier_list = [identifier(x) for x in realemas]
    known = {n["id"] for n in registry(repo)["nodes"] if n["kind"] == "realema" and n.get("status", "active") == "active"}
    if set(identifier_list) - known:
        raise NyamagiaError("Unknown realema: " + ", ".join(sorted(set(identifier_list) - known)))
    run_id = "RUN-" + uuid.uuid4().hex[:16]
    rel = f"{STATE}/runs/{run_id}.json"
    value = {"schema": "nyamagia.run/v1", "id": run_id, "status": "open", "created": now(),
             "label": nonempty(label, "label"), "intent": nonempty(intent, "intent"),
             "realemas": identifier_list, "head": head(repo), "base": worktree(repo),
             "framework_digest": digest(canonical(policy))}
    with writer_lock(repo):
        transaction(repo, {rel: json_bytes(value)}, {rel: None}, "begin work unit")
    return {"id": run_id, "path": rel, "files_in_base": len(value["base"]),
            "summary": "Captured the current worktree, including preexisting edits. Begin does not authorize work."}


def load_run(repo, run_id):
    identifier(run_id)
    rel = f"{STATE}/runs/{run_id}.json"
    value = read_json(safe_path(repo, rel))
    if value.get("schema") != "nyamagia.run/v1" or value.get("id") != run_id:
        raise NyamagiaError("Invalid run record.")
    return rel, value


def build_report(repo, run_id, notes=None):
    _, run = load_run(repo, run_id)
    current = worktree(repo)
    notes = notes or {}
    described = notes.get("files", {})
    if not isinstance(described, dict):
        raise NyamagiaError("Report notes.files must map full paths to descriptions.")
    changes = []
    enrolled = protected_hashes(repo)
    for rel in sorted(set(run["base"]) | set(current)):
        before, after = run["base"].get(rel), current.get(rel)
        if before == after:
            continue
        detail = described.get(rel, {})
        if not isinstance(detail, dict):
            raise NyamagiaError(f"Expected a description object for {rel}")
        changes.append({"path": rel, "action": "create" if before is None else "delete" if after is None else "modify",
                        "before": before, "after": after, "protected": rel in enrolled,
                        "summary": detail.get("summary"), "decision": detail.get("decision"),
                        "evidence": detail.get("evidence", []), "realemas": detail.get("realemas", []),
                        "proposal": detail.get("proposal")})
    missing = [c["path"] for c in changes if not isinstance(c["summary"], str) or not c["summary"].strip()]
    return {"schema": "nyamagia.report/v1", "run": run_id, "label": run["label"], "intent": run["intent"],
            "baseline_head": run["head"], "current_head": head(repo), "changes": changes,
            "missing_summaries": missing, "unmatched_notes": sorted(set(described) - {c["path"] for c in changes}),
            "effects": notes.get("effects", []), "evidence": notes.get("evidence", []),
            "unresolved": notes.get("unresolved", []), "outcome": notes.get("outcome"),
            "template_review": notes.get("template_review"), "realemas": run["realemas"],
            "limits": "Changes since the snapshot, not proof of authorship. Ignored files outside protected paths, external services and submodule internals require explicit effect notes."}


def finish(repo, run_id, notes):
    with writer_lock(repo):
        return finish_locked(repo, run_id, notes)


def finish_locked(repo, run_id, notes):
    require_clean_policy(repo)
    rel, run = load_run(repo, run_id)
    if run.get("status") != "open":
        raise NyamagiaError("This run is already closed.")
    run_hash = file_hash(repo, rel)
    report = build_report(repo, run_id, notes)
    if report["missing_summaries"]:
        raise NyamagiaError("Missing full-path summaries: " + ", ".join(report["missing_summaries"]))
    if report["outcome"] not in ("completed", "completed-with-pending", "blocked"):
        raise NyamagiaError("Set an explicit outcome: completed, completed-with-pending or blocked.")
    if not isinstance(report["evidence"], list) or not report["evidence"]:
        raise NyamagiaError("Provide verification evidence, including checks not run and why where relevant.")
    valid_decisions = {"implemented", "description-updated", "proposal-pending", "no-semantic-change", "blocked"}
    for change in report["changes"]:
        if change["decision"] not in valid_decisions:
            raise NyamagiaError(f"Missing reconciliation decision for {change['path']}")
        if change["decision"] == "proposal-pending" and not change["proposal"]:
            raise NyamagiaError(f"Name the pending proposal for {change['path']}")
    if report["outcome"] == "completed" and report["unresolved"]:
        raise NyamagiaError("Unresolved decisions require completed-with-pending or blocked.")
    if any(c["protected"] for c in report["changes"]):
        check_template_review(report["template_review"])
    report["closed"] = now()
    report_rel = f"{STATE}/reports/{run_id}.json"
    run.update(status="closed", closed=report["closed"], report=report_rel)
    # A new file or edit after the reviewed report invalidates this closure.
    require_clean_policy(repo)
    if build_report(repo, run_id, notes)["changes"] != report["changes"]:
        raise NyamagiaError("Worktree changed while closing. Review the new paths first.")
    journal = transaction(repo, {rel: json_bytes(run), report_rel: json_bytes(report)},
                          {rel: run_hash, report_rel: None}, "close reconciled work unit")
    return {"status": "closed", "outcome": report["outcome"], "report": report_rel,
            "changed_files": report["changes"], "journal": journal,
            "summary": "Recorded the declared reconciliation; semantic conclusions remain human/agent judgments."}


def check_template_review(value):
    if not isinstance(value, dict) or not isinstance(value.get("paths"), list):
        raise NyamagiaError("Include template_review with paths[] and assessment, even when no template is affected.")
    for rel in value["paths"]:
        relative(rel)
    nonempty(value.get("assessment"), "template_review.assessment")


def check_agent_assessment(value):
    if value is None:
        return None
    if not isinstance(value, dict) or value.get("status") not in {
            "supported", "supported-with-conditions", "not-endorsed", "unable-to-evaluate"}:
        raise NyamagiaError("agent_assessment needs an explicit supported/conditional/objecting/uncertain status.")
    if not isinstance(value.get("reasons"), list) or not value["reasons"]:
        raise NyamagiaError("agent_assessment.reasons must explain the contextual evaluation.")
    for reason in value["reasons"]:
        nonempty(reason, "assessment reason")
    if not isinstance(value.get("reservations", []), list):
        raise NyamagiaError("assessment reservations must be a list.")
    for reservation in value.get("reservations", []):
        nonempty(reservation, "assessment reservation")
    return copy.deepcopy(value)


def accepted_content(repo, accepted, path, sources):
    sha = accepted["files"].get(path)
    if sha is None:
        return None
    if path in accepted.get("contents", {}):
        return base64.b64decode(accepted["contents"][path], validate=True)
    current = optional_bytes(repo, path)
    if current is not None and digest(current) == sha:
        return current
    source = sources.get(path)
    if source:
        candidate = optional_bytes(repo, relative(source))
        if candidate is not None and digest(candidate) == sha:
            return candidate
    raise NyamagiaError(f"Recover the accepted content for legacy path {path} and supply accepted_sources[path]; its bytes must match the accepted hash. No baseline is reset.")


def proposal_scope(accepted, target, entry):
    old = accepted.get("scope", {}).get(target)
    requested = entry.get("enroll")
    if accepted["schema"].endswith("/v1"):
        if requested is not None or not is_protected(target):
            raise NyamagiaError("Legacy v1 scope cannot be expanded implicitly. Use a reviewed v2 adoption first.")
        return {"mode": "file"}
    if requested is not None:
        validate_scope({target: requested})
        nonempty(entry.get("enrollment_reason"), "enrollment_reason")
        return requested
    if old is not None:
        return old
    if is_owned_normative(target):
        return {"mode": "file"}
    raise NyamagiaError(f"The path is not enrolled. Include enroll and enrollment_reason to propose adopting its agreement: {target}")


def outside_block(data, entry):
    selected = scope_bytes(data, entry)
    if data is None:
        return None
    return data.replace(selected, b"\0NYAMAGIA-ENROLLED-BLOCK\0", 1) if selected is not None else data


def propose(repo, spec, reconcile=False):
    accepted, policy, drift = policy_status(repo)
    if drift and not reconcile:
        require_clean_policy(repo)
    if spec.get("schema") not in ("nyamagia.proposal-spec/v1", "nyamagia.proposal-spec/v2"):
        raise NyamagiaError("Unsupported proposal specification schema.")
    title = nonempty(spec.get("title"), "title")
    reason = nonempty(spec.get("reason"), "reason")
    impact = nonempty(spec.get("impact"), "impact")
    check_template_review(spec.get("template_review"))
    assessment = check_agent_assessment(spec.get("agent_assessment"))
    if not isinstance(spec.get("changes"), list) or not spec["changes"]:
        raise NyamagiaError("A proposal needs at least one concrete change.")
    sources = spec.get("accepted_sources", {})
    if not isinstance(sources, dict):
        raise NyamagiaError("accepted_sources must map legacy paths to recoverable source paths.")
    changes, seen, total = [], set(), 0
    for entry in spec["changes"]:
        target = relative(entry.get("path"))
        scope = proposal_scope(accepted, target, entry)
        if target.casefold() in seen:
            raise NyamagiaError(f"Duplicate target: {target}")
        seen.add(target.casefold())
        before = optional_bytes(repo, target)
        action = entry.get("action", "write")
        if action == "delete":
            if before is None or "source" in entry:
                raise NyamagiaError("Delete requires an existing file and no source.")
            if scope["mode"] == "block":
                raise NyamagiaError("Block enrollment does not authorize deleting its whole shared file. Propose updated block content or explicitly review whole-file enrollment.")
            after, content = None, None
        elif action == "write":
            source = safe_path(repo, relative(entry.get("source")))
            if not source.is_file():
                raise NyamagiaError(f"Draft source missing: {source}")
            after = source.read_bytes()
            try:
                content = after.decode("utf-8")
            except UnicodeDecodeError as exc:
                raise NyamagiaError("Contract proposals must be UTF-8 text.") from exc
        else:
            raise NyamagiaError(f"Unsupported proposal action: {action}")
        selected_after = scope_bytes(after, scope)
        if after is not None and selected_after is None:
            raise NyamagiaError(f"Proposed block is missing: {target}")
        if scope["mode"] == "block" and outside_block(before, scope) != outside_block(after, scope):
            raise NyamagiaError(f"A block-scoped proposal may not rewrite outside context: {target}. Review whole-file enrollment if migration requires it.")
        prior = accepted_content(repo, accepted, target, sources) if reconcile else None
        selected_before = scope_bytes(before, scope)
        changed_scope = accepted["schema"].endswith("/v2") and (target not in accepted["scope"] or scope != accepted["scope"][target])
        accepted_differs = accepted["files"].get(target) != (digest(selected_after) if selected_after is not None else None)
        if before == after and not (reconcile and accepted_differs) and not changed_scope:
            raise NyamagiaError(f"No content or enrollment change: {target}")
        total += len(before or b"") + len(after or b"") + len(prior or b"")
        if total > 2 * 1024 * 1024:
            raise NyamagiaError("Split this proposal into reviewable units smaller than 2 MiB including before-images.")
        old_text = (before or b"").decode("utf-8")
        new_text = content or ""
        change = {"path": target, "action": action,
                  "summary": nonempty(entry.get("summary"), "change summary"),
                  "before_hash": digest(before) if before is not None else None,
                  "after_hash": digest(after) if after is not None else None,
                  "content": content, "scope": scope,
                  "enrollment_reason": entry.get("enrollment_reason"),
                  "diff": "".join(difflib.unified_diff(old_text.splitlines(True), new_text.splitlines(True),
                                                     fromfile="a/" + target, tofile="b/" + target))}
        if reconcile:
            change["reconciliation"] = {
                "accepted": {"hash": accepted["files"].get(target),
                             "scope": accepted.get("scope", {}).get(target, {"mode": "file"}),
                             "content": prior.decode("utf-8") if prior is not None else None},
                "observed": {"hash": change["before_hash"], "content": old_text if before is not None else None,
                             "scoped_hash": digest(selected_before) if selected_before is not None else None},
                "proposed": {"hash": change["after_hash"], "content": content,
                             "scoped_hash": digest(selected_after) if selected_after is not None else None},
                "provenance": nonempty(entry.get("provenance", "Unknown; review this divergence with the human."), "provenance"),
            }
        changes.append(change)
    proposal_id = "P-" + uuid.uuid4().hex[:16]
    payload = {"id": proposal_id, "created": now(), "title": title, "reason": reason, "impact": impact,
               "mode": "reconcile" if reconcile else "evolve", "evidence": spec.get("evidence", []),
               "changes": changes, "framework_digest": digest(canonical(policy)),
               "accepted_baseline_hash": file_hash(repo, ACCEPTED),
               "context_digest": digest(canonical(observed_context(repo, accepted))),
               "unresolved_drift": [v for v in drift if v["path"].casefold() not in seen],
               "template_review": spec["template_review"]}
    if assessment is not None:
        payload["agent_assessment"] = assessment
    if "decision_group" in spec:
        payload["decision_group"] = nonempty(spec["decision_group"], "decision_group")
    obj = {"schema": "nyamagia.proposal/v2", "status": "pending", "payload": payload,
           "consent_digest": digest(canonical(payload))}
    rel = f"{ROOT}/pending/{proposal_id}/proposal.json"
    with writer_lock(repo):
        if proposal_stale(repo, payload):
            raise NyamagiaError("Observed context or accepted framework changed during proposal creation.")
        transaction(repo, {rel: json_bytes(obj)}, {rel: None}, "create pending reconciliation" if reconcile else "create pending proposal")
    return {"id": proposal_id, "path": rel, "status": "pending", "mode": payload["mode"],
            "consent_digest": obj["consent_digest"],
            "changes": [{k: c[k] for k in ("path", "summary", "before_hash", "after_hash")} for c in changes],
            "unresolved_drift": payload["unresolved_drift"],
            "summary": "Draft only. Review the exact proposal and any open differences before human authorization."}


def load_proposal(repo, proposal_id):
    identifier(proposal_id)
    rel = f"{ROOT}/pending/{proposal_id}/proposal.json"
    obj = read_json(safe_path(repo, rel))
    if obj.get("schema") not in ("nyamagia.proposal/v1", "nyamagia.proposal/v2") or obj.get("payload", {}).get("id") != proposal_id:
        raise NyamagiaError("Invalid proposal record.")
    if digest(canonical(obj["payload"])) != obj.get("consent_digest"):
        raise NyamagiaError("Proposal content no longer matches its digest. Create a new proposal.")
    return rel, obj


def proposal_stale(repo, value):
    accepted, current, drift = policy_status(repo)
    stale = (bool(drift) and value.get("mode", "evolve") != "reconcile") or digest(canonical(current)) != value["framework_digest"]
    if "accepted_baseline_hash" in value:
        stale = stale or file_hash(repo, ACCEPTED) != value["accepted_baseline_hash"]
    if "context_digest" in value:
        stale = stale or digest(canonical(observed_context(repo, accepted))) != value["context_digest"]
    for change in value["changes"]:
        stale = stale or file_hash(repo, change["path"]) != change["before_hash"]
    return stale


def pending_proposals(repo):
    """Summarize the local decision queue without changing proposal state."""
    folder = safe_path(repo, f"{ROOT}/pending/README.md").parent
    result = {"schema": "nyamagia.pending/v1", "ready": [], "stale": []}
    try:
        entries = sorted(folder.iterdir())
    except FileNotFoundError:
        return result
    for entry in entries:
        if not entry.name.startswith("P-"):
            continue
        _, record = load_proposal(repo, entry.name)
        if record["status"] in ("applied", "withdrawn"):
            continue
        if record["status"] != "pending":
            raise NyamagiaError(f"Unknown proposal status for {entry.name}")
        payload = record["payload"]
        group = "stale" if proposal_stale(repo, payload) else "ready"
        result[group].append({"id": entry.name, "title": payload["title"]})
    return result


def review(repo, proposal_id):
    _, obj = load_proposal(repo, proposal_id)
    value = obj["payload"]
    return {"schema": "nyamagia.review/v2", "status": obj["status"], "stale": proposal_stale(repo, value),
            "consent_digest": obj["consent_digest"], **value,
            "instruction": "Read every full path, summary, consequence, scoped enrollment and diff. Agent assessment and human authorization remain distinct. Only an explicit human decision about this digest authorizes apply."}


def apply_proposal(repo, proposal_id, accept, by, evidence):
    by, evidence = nonempty(by, "human approver"), nonempty(evidence, "authorization evidence")
    with writer_lock(repo):
        rel, obj = load_proposal(repo, proposal_id)
        if obj["status"] != "pending" or obj["consent_digest"] != accept:
            raise NyamagiaError("Only the reviewed, pending proposal with the exact consent digest may be applied.")
        if proposal_stale(repo, obj["payload"]):
            raise NyamagiaError("Accepted/observed context changed since this proposal. Preserve it and propose again.")
        proposal_hash, accepted_hash = file_hash(repo, rel), file_hash(repo, ACCEPTED)
        accepted = copy.deepcopy(baseline(repo))
        writes, expected = {}, {}
        for change in obj["payload"]["changes"]:
            path = relative(change["path"])
            scope = change.get("scope", {"mode": "file"})
            if accepted["schema"].endswith("/v1") and not is_protected(path):
                raise NyamagiaError(f"Not a legacy normative path: {path}")
            validate_scope({path: scope})
            content = change["content"].encode("utf-8") if change["content"] is not None else None
            if (digest(content) if content is not None else None) != change["after_hash"]:
                raise NyamagiaError(f"Invalid proposed content hash: {path}")
            if path in writes:
                raise NyamagiaError("Duplicate proposal path.")
            writes[path], expected[path] = content, change["before_hash"]
            scoped = scope_bytes(content, scope)
            if content is None:
                accepted["files"].pop(path, None)
                if accepted["schema"].endswith("/v2"):
                    accepted["scope"].pop(path, None)
                    accepted["contents"].pop(path, None)
            else:
                accepted["files"][path] = digest(scoped)
                if accepted["schema"].endswith("/v2"):
                    accepted["scope"][path] = scope
                    accepted["contents"][path] = base64.b64encode(scoped).decode("ascii")
                    accepted["inactive_paths"] = [p for p in accepted.get("inactive_paths", []) if p != path]
            if path in accepted.get("observed", {}):
                accepted["observed"][path] = change["after_hash"]
        # Validate the prospective active graph before mutating any target.
        registry(repo, writes)
        approval = {"by": by, "evidence": evidence, "digest": accept, "at": now(),
                    "scope": "This exact proposal only; no future, remote or host permissions implied."}
        accepted.update(updated=approval["at"], approval=approval)
        obj.update(status="applied", approval=approval)
        receipt_rel = f"{ROOT}/history/decisions/{proposal_id}.json"
        receipt = {"schema": "nyamagia.decision/v2", "id": proposal_id,
                   "mode": obj["payload"].get("mode", "evolve"),
                   "title": obj["payload"]["title"], "reason": obj["payload"]["reason"],
                   "impact": obj["payload"]["impact"], "approval": approval,
                   "changes": [{k: c.get(k) for k in ("path", "summary", "before_hash", "after_hash", "scope", "enrollment_reason")}
                               for c in obj["payload"]["changes"]],
                   "unresolved_drift": obj["payload"].get("unresolved_drift", []),
                   "template_review": obj["payload"]["template_review"]}
        for key in ("agent_assessment", "decision_group"):
            if key in obj["payload"]:
                receipt[key] = obj["payload"][key]
        writes.update({rel: json_bytes(obj), ACCEPTED: json_bytes(accepted), receipt_rel: json_bytes(receipt)})
        expected.update({rel: proposal_hash, ACCEPTED: accepted_hash, receipt_rel: None})
        journal = transaction(repo, writes, expected, "apply human-reviewed reconciliation" if receipt["mode"] == "reconcile" else "apply human-reviewed contract proposal")
    return {"status": "applied", "receipt": receipt_rel, "journal": journal,
            "changes": receipt["changes"], "unresolved_drift": receipt["unresolved_drift"],
            "bookkeeping_paths": [rel, ACCEPTED, receipt_rel, journal],
            "next": "Concordia: check actual results and affected templates; remaining unaccepted differences stay visible.",
            "limits": "The digest detects stale content. The --by and --evidence fields record a decision, not authenticated identity."}

def reject(repo, proposal_id, reason):
    with writer_lock(repo):
        rel, obj = load_proposal(repo, proposal_id)
        if obj["status"] != "pending":
            raise NyamagiaError("Only a pending proposal can be withdrawn.")
        expected = file_hash(repo, rel)
        obj.update(status="withdrawn", withdrawal={"at": now(), "reason": nonempty(reason, "reason")})
        transaction(repo, {rel: json_bytes(obj)}, {rel: expected}, "withdraw pending proposal")
    return {"status": "withdrawn", "path": rel}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default=".", help="Exact Git repository root")
    parser.add_argument("--format", choices=("text", "json"), default="json")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor", help="Check structural integrity without writes")
    sub.add_parser("pending", help="List local proposals awaiting a decision or refresh")
    g = sub.add_parser("graph", help="Show declared relationships; this is not a host permission graph")
    g.add_argument("--focus")
    g.add_argument("--depth", type=int, choices=range(0, 6), default=1)
    g.add_argument("--view", choices=("json", "mermaid"), default="mermaid")
    spell = sub.add_parser("spell", help="Read one contract; never executes it")
    spell.add_argument("name")
    b = sub.add_parser("begin", help="Capture a worktree baseline for a work unit")
    b.add_argument("--label", required=True)
    b.add_argument("--intent", required=True)
    b.add_argument("--realema", action="append", default=[])
    for command in ("report", "finish"):
        p = sub.add_parser(command)
        p.add_argument("--run", required=True)
        p.add_argument("--notes", required=command == "finish", help="Repo-relative JSON notes")
    p = sub.add_parser("propose", help="Create inert pending data; does not activate rules")
    p.add_argument("--spec", required=True, help="Repo-relative JSON specification")
    p = sub.add_parser("reconcile", help="Propose accepted/observed/proposed states without restoring drift")
    p.add_argument("--spec", required=True, help="Repo-relative JSON specification")
    p = sub.add_parser("review", help="Show exact proposal, diffs and digest")
    p.add_argument("--id", required=True)
    p = sub.add_parser("apply", help="Apply the exact human-authorized proposal")
    p.add_argument("--id", required=True)
    p.add_argument("--accept", required=True)
    p.add_argument("--by", required=True)
    p.add_argument("--evidence", required=True)
    p = sub.add_parser("withdraw", help="Keep a proposal as withdrawn history")
    p.add_argument("--id", required=True)
    p.add_argument("--reason", required=True)
    p = sub.add_parser("recover", help="Inspect or restore an interrupted transaction")
    p.add_argument("--journal", required=True)
    p.add_argument("--accept", help="Omit to inspect; provide reviewed journal digest to restore")
    args = parser.parse_args(argv)
    try:
        repo = ensure_repo(args.repo)
        if args.command == "doctor":
            result = doctor(repo)
        elif args.command == "pending":
            result = pending_proposals(repo)
        elif args.command == "graph":
            result = graph(repo, args.focus, args.depth)
            if args.view == "mermaid":
                print(mermaid(result))
                return 0
        elif args.command == "spell":
            print(read_spell(repo, args.name))
            return 0
        elif args.command == "begin":
            result = begin(repo, args.label, args.intent, args.realema)
        elif args.command in ("report", "finish"):
            notes = read_json(safe_path(repo, args.notes)) if args.notes else None
            result = build_report(repo, args.run, notes) if args.command == "report" else finish(repo, args.run, notes)
        elif args.command in ("propose", "reconcile"):
            result = propose(repo, read_json(safe_path(repo, args.spec)), reconcile=args.command == "reconcile")
        elif args.command == "review":
            result = review(repo, args.id)
        elif args.command == "apply":
            result = apply_proposal(repo, args.id, args.accept, args.by, args.evidence)
        elif args.command == "withdraw":
            result = reject(repo, args.id, args.reason)
        elif args.command == "recover":
            if args.accept:
                result = recover(repo, args.journal, args.accept)
            else:
                if not args.journal.startswith(f"{CONTROL}/transactions/"):
                    raise NyamagiaError("Expected a local transaction journal path.")
                journal = read_json(safe_path(repo, args.journal))
                result = {"journal": args.journal, "consent_digest": digest(canonical(journal)), "content": journal}
        if args.format == "json":
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        return 1 if args.command == "doctor" and not result["ok"] else 0
    except (NyamagiaError, OSError, UnicodeError, ValueError, TypeError, KeyError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
