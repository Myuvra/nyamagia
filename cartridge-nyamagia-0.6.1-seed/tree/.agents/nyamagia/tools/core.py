"""Nyamagia local integrity primitives. Standard library; no network or Git writes."""
from __future__ import annotations

import base64
import contextlib
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import tempfile
import uuid
from datetime import datetime, timezone

VERSION = "0.2.0"
ROOT = ".agents/nyamagia"
STATE = f"{ROOT}/state"
CONTROL = ".nyamagia"
PROTECTED_FILES = {
    "AGENTS.md", ".github/copilot-instructions.md", ".codex/config.toml",
    f"{CONTROL}/roadmaps/AGENTS.md", ".roadmap-kit/config.json",
    f"{ROOT}/INDEX.md", f"{ROOT}/GRAMMAR.md", f"{ROOT}/ETYMOLOGY.md",
    f"{ROOT}/registry.json", f"{ROOT}/preferences.json", f"{ROOT}/SPELLBOOK.md",
    f"{ROOT}/memory/IDENTITY.md", f"{ROOT}/adoption.json",
}
PROTECTED_PREFIXES = tuple(f"{ROOT}/{name}/" for name in (
    "contracts", "roles", "spells", "realemas", "teselas", "snippets", "templates", "workflows", "schemas", "tools"
)) + (".agents/skills/", ".github/agents/", ".codex/agents/", f"{CONTROL}/roadmaps/templates/", f"{CONTROL}/roadmaps/workflows/")


def is_protected(rel):
    """Normative surfaces; generated local state and pending drafts are not active rules."""
    relative(rel)
    if "__pycache__" in PurePosixPath(rel).parts or rel.endswith((".pyc", ".pyo")):
        return False
    return rel in PROTECTED_FILES or rel.startswith(PROTECTED_PREFIXES)


def legacy_protected_hashes(repo):
    paths = set()
    for rel in PROTECTED_FILES:
        p = safe_path(repo, rel)
        if p.exists():
            paths.add(rel)
    for prefix in PROTECTED_PREFIXES:
        folder = Path(repo) / prefix
        # safe_path checks an imaginary file as well as every parent.
        safe_path(repo, prefix + "nyamagia-path-check")
        if not folder.exists():
            continue
        for base, dirs, files in os.walk(folder, followlinks=False):
            dirs[:] = [d for d in dirs if d != "__pycache__"]
            for d in dirs:
                if (Path(base) / d).is_symlink():
                    raise NyamagiaError(f"Symlink in protected context: {Path(base) / d}")
            for name in files:
                rel = (Path(base) / name).relative_to(repo).as_posix()
                if is_protected(rel):
                    paths.add(rel)
    return {rel: file_hash(repo, rel) for rel in sorted(paths)}


def validate_scope(scope):
    """Validate explicitly enrolled files/blocks; scope never grants host authority."""
    if not isinstance(scope, dict):
        raise NyamagiaError("An accepted scope must be a path-to-scope object.")
    seen = set()
    for rel, entry in scope.items():
        relative(rel)
        if rel.casefold() in seen or not isinstance(entry, dict):
            raise NyamagiaError(f"Duplicate or malformed enrolled scope: {rel}")
        seen.add(rel.casefold())
        if rel.startswith((f"{ROOT}/state/", f"{ROOT}/pending/", f"{ROOT}/drafts/", f"{ROOT}/history/", f"{CONTROL}/")):
            raise NyamagiaError(f"Local records cannot become normative scope: {rel}")
        if entry.get("mode") not in ("file", "block"):
            raise NyamagiaError(f"Scope mode must be file or block: {rel}")
        if entry["mode"] == "block":
            for name in ("begin", "end"):
                value = entry.get(name)
                if not isinstance(value, str) or not value or any(c in value for c in ("\n", "\r", "\0")):
                    raise NyamagiaError(f"Block scope needs single-line {name} marker: {rel}")
            if entry["begin"] == entry["end"]:
                raise NyamagiaError(f"Block markers must differ: {rel}")
    return scope


def scope_bytes(content, entry):
    """Select enrolled bytes, preserving all outside text as separately observed context."""
    if content is None or entry["mode"] == "file":
        return content
    begin, end = entry["begin"].encode("utf-8"), entry["end"].encode("utf-8")
    a, b = content.count(begin), content.count(end)
    if not a and not b:
        return None
    if a != 1 or b != 1:
        raise NyamagiaError("Enrolled block markers are missing or ambiguous.")
    start, finish = content.index(begin), content.index(end) + len(end)
    if finish <= start:
        raise NyamagiaError("Enrolled block markers are reversed.")
    return content[start:finish]


def scoped_snapshot(repo, scope, overrides=None):
    validate_scope(scope)
    overrides = overrides or {}
    return {rel: scope_bytes(overrides[rel] if rel in overrides else optional_bytes(repo, rel), entry)
            for rel, entry in sorted(scope.items())}


def make_accepted(repo, scope, observed=None, overrides=None):
    """Build a proposed v2 baseline from exact planned bytes; caller must obtain approval."""
    snapshot = scoped_snapshot(repo, scope, overrides)
    missing = [rel for rel, data in snapshot.items() if data is None]
    if missing:
        raise NyamagiaError("Enrolled files or blocks are missing: " + ", ".join(missing))
    observed = observed or {}
    overrides = overrides or {}
    if isinstance(observed, (list, tuple, set)):
        observed = {relative(rel): digest(overrides[rel]) if rel in overrides and overrides[rel] is not None
                    else (None if rel in overrides else file_hash(repo, rel)) for rel in observed}
    if not isinstance(observed, dict):
        raise NyamagiaError("Observed context must be paths or a path-to-hash object.")
    for rel, value in observed.items():
        relative(rel)
        if value is not None and (not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{64}", value)):
            raise NyamagiaError(f"Invalid observed context hash: {rel}")
    return {"schema": "nyamagia.accepted/v2", "updated": now(), "activation": "active",
            "scope": scope, "files": {rel: digest(data) for rel, data in snapshot.items()},
            "contents": {rel: base64.b64encode(data).decode("ascii") for rel, data in snapshot.items()},
            "observed": dict(sorted(observed.items())), "inactive_paths": []}


def is_owned_normative(rel):
    return rel.startswith(f"{ROOT}/") and is_protected(rel)


def owned_normative_paths(repo):
    root = Path(repo) / ROOT
    if not root.exists():
        return set()
    paths = set()
    safe_path(repo, f"{ROOT}/nyamagia-path-check")
    for base, dirs, files in os.walk(root, followlinks=False):
        dirs[:] = [d for d in dirs if d not in ("__pycache__", "state", "pending", "drafts", "history")]
        for d in dirs:
            if (Path(base) / d).is_symlink():
                raise NyamagiaError(f"Symlink in Nyamagia context: {Path(base) / d}")
        for name in files:
            rel = (Path(base) / name).relative_to(repo).as_posix()
            if is_owned_normative(rel):
                paths.add(rel)
    return paths


def protected_hashes(repo, accepted=None):
    """Observe only adopted v2 scope plus unaccepted new Nyamagia definitions.

    Legacy v1 baselines deliberately keep their old broad semantics until a
    reviewed installer adoption migrates them. Never silently reset that scope.
    """
    if accepted is None:
        path = safe_path(repo, f"{STATE}/accepted.json")
        accepted = read_json(path) if path.exists() else None
    if not accepted or accepted.get("schema") == "nyamagia.accepted/v1":
        return legacy_protected_hashes(repo)
    if accepted.get("schema") != "nyamagia.accepted/v2":
        raise NyamagiaError("Unsupported accepted baseline schema.")
    scope = validate_scope(accepted.get("scope"))
    result = {}
    for rel, entry in sorted(scope.items()):
        content = optional_bytes(repo, rel)
        try:
            value = scope_bytes(content, entry)
            result[rel] = digest(value) if value is not None else None
        except NyamagiaError:
            # Preserve malformed observed blocks as divergence, so a proposal can
            # explicitly enroll/reconstruct the whole agreement rather than restore it.
            result[rel] = digest(b"nyamagia-invalid-scope\0" + (content or b""))
    inactive = accepted.get("inactive_paths", [])
    if not isinstance(inactive, list):
        raise NyamagiaError("inactive_paths must be an explicit path list.")
    for rel in inactive:
        relative(rel)
    for rel in sorted(owned_normative_paths(repo) - set(result) - set(inactive)):
        result[rel] = file_hash(repo, rel)
    return result


class NyamagiaError(Exception):
    pass


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")


def read_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise NyamagiaError(f"Could not read JSON {path}: {exc}") from exc


def relative(value):
    if not isinstance(value, str) or not value or any(c in value for c in ("\\", ":", "\0", "\n", "\r")):
        raise NyamagiaError(f"Invalid relative path: {value!r}")
    p = PurePosixPath(value)
    if p.is_absolute() or any(x in ("", ".", "..") for x in value.split("/")):
        raise NyamagiaError(f"Path outside the supported contract: {value!r}")
    if any(x.casefold() == ".git" for x in p.parts):
        raise NyamagiaError("Git metadata may not be modified.")
    # Reject Windows device names and ambiguous aliases on every platform.
    for part in p.parts:
        stem = part.split(".")[0].upper()
        if part.endswith((" ", ".")) or stem in {"CON", "PRN", "AUX", "NUL"} or re.fullmatch(r"(COM|LPT)[1-9]", stem):
            raise NyamagiaError(f"Nonportable filename: {part}")
    return value


def safe_path(repo, rel):
    relative(rel)
    root = Path(repo).resolve()
    current = root
    for part in PurePosixPath(rel).parts:
        current = current / part
        if current.is_symlink():
            raise NyamagiaError(f"Symlink not permitted: {rel}")
        if current.exists():
            info = current.lstat()
            if getattr(info, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0):
                raise NyamagiaError(f"Reparse point not permitted: {rel}")
        if current != root and current.exists() and current != root / rel and not current.is_dir():
            raise NyamagiaError(f"A parent is not a directory: {rel}")
    if current.exists() and not current.is_file():
        raise NyamagiaError(f"Expected a file: {rel}")
    return current


def optional_bytes(repo, rel):
    path = safe_path(repo, rel)
    return path.read_bytes() if path.exists() else None


def file_hash(repo, rel):
    data = optional_bytes(repo, rel)
    return digest(data) if data is not None else None


def ensure_repo(value):
    path = Path(value).expanduser().resolve()
    if not path.is_dir():
        raise NyamagiaError(f"Repository does not exist: {path}")
    result = subprocess.run(["git", "-C", str(path), "rev-parse", "--show-toplevel"],
                            text=True, capture_output=True, check=False)
    if result.returncode or Path(result.stdout.strip()).resolve() != path:
        raise NyamagiaError("Use the exact root of an existing Git repository.")
    return path


def git(repo, *args, binary=False):
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True,
                            text=not binary, check=False)
    if result.returncode:
        message = result.stderr.decode(errors="replace") if binary else result.stderr
        raise NyamagiaError(f"Git could not inspect the repository: {message.strip()}")
    return result.stdout


def write_atomic(path, data, mode=None):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if mode is None:
        mode = stat.S_IMODE(path.stat().st_mode) if path.exists() else 0o644
    fd, temp = tempfile.mkstemp(prefix=".nyamagia-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(temp, mode)
        os.replace(temp, path)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


def open_transactions(repo):
    folder = Path(repo) / CONTROL / "transactions"
    if not folder.exists():
        return []
    result = []
    for item in sorted(folder.glob("*.json")):
        rel = item.relative_to(repo).as_posix()
        entry = read_json(safe_path(repo, rel))
        if entry.get("status") in ("prepared", "recovery-required"):
            result.append(rel)
    return result


@contextlib.contextmanager
def writer_lock(repo, allow_recovery=False):
    lock = safe_path(repo, f"{CONTROL}/write.lock")
    lock.parent.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise NyamagiaError("The .nyamagia/write.lock exists. Do not break it while a writer is active.") from exc
    try:
        with os.fdopen(fd, "w") as f:
            f.write(f"pid={os.getpid()}\ncreated={now()}\n")
        if not allow_recovery and open_transactions(repo):
            raise NyamagiaError("An interrupted transaction requires inspection and recovery before further writes.")
        yield
    finally:
        lock.unlink(missing_ok=True)


def _record_matches(repo, record, stage):
    """Compare content and, for current journals, filesystem permissions."""
    if file_hash(repo, record["path"]) != record[f"{stage}_hash"]:
        return False
    if record[f"{stage}_hash"] is None or f"{stage}_mode" not in record:
        # Old v1 journals recorded only bytes. Do not invent their lost mode.
        return True
    path = safe_path(repo, record["path"])
    return path.exists() and stat.S_IMODE(path.stat().st_mode) == record[f"{stage}_mode"]


def _restore_record(repo, record):
    """Restore only a recorded post-write state; leave external edits intact."""
    if _record_matches(repo, record, "before"):
        return
    if not _record_matches(repo, record, "after"):
        raise NyamagiaError(f"External edit prevents restoration: {record['path']}")
    target = safe_path(repo, record["path"])
    if record["before"] is None:
        target.unlink(missing_ok=True)
    else:
        write_atomic(target, base64.b64decode(record["before"], validate=True),
                     mode=record.get("before_mode"))
    if not _record_matches(repo, record, "before"):
        raise NyamagiaError(f"Restored file does not match its backup: {record['path']}")


def transaction(repo, writes, expected, label, fault_after=None):
    """Rollback on exceptions; durable journal for a process interruption.

    This is cooperative local integrity, not an access-control boundary.
    The caller must already hold writer_lock. writes maps paths to bytes or None.
    """
    if set(writes) != set(expected):
        raise NyamagiaError("Every write requires a hash precondition.")
    seen = set()
    for rel, data in writes.items():
        relative(rel)
        if rel.casefold() in seen:
            raise NyamagiaError("Duplicate paths under case-insensitive comparison.")
        seen.add(rel.casefold())
        if data is not None and not isinstance(data, bytes):
            raise NyamagiaError("A write must contain bytes.")
        if file_hash(repo, rel) != expected[rel]:
            raise NyamagiaError(f"The base changed since review: {rel}")
    records = []
    for rel, data in writes.items():
        before = optional_bytes(repo, rel)
        if (digest(before) if before is not None else None) != expected[rel]:
            raise NyamagiaError(f"The base changed while taking its snapshot: {rel}")
        before_mode = stat.S_IMODE(safe_path(repo, rel).stat().st_mode) if before is not None else None
        records.append({"path": rel, "before_hash": expected[rel],
                        "after_hash": digest(data) if data is not None else None,
                        "before": base64.b64encode(before).decode() if before is not None else None,
                        "before_mode": before_mode,
                        "after_mode": (before_mode if before_mode is not None else
                                       (0o666 if os.name == "nt" else 0o644)) if data is not None else None})
    journal = {"schema": "nyamagia.transaction/v1", "id": uuid.uuid4().hex,
               "created": now(), "label": label, "status": "prepared", "records": records}
    journal_rel = f"{CONTROL}/transactions/{journal['id']}.json"
    journal_path = safe_path(repo, journal_rel)
    write_atomic(journal_path, json_bytes(journal))
    try:
        for index, record in enumerate(records):
            rel, data = record["path"], writes[record["path"]]
            if not _record_matches(repo, record, "before"):
                raise NyamagiaError(f"Concurrent external write: {rel}")
            target = safe_path(repo, rel)
            if data is None:
                target.unlink(missing_ok=True)
            else:
                write_atomic(target, data)
            if fault_after is not None and index + 1 >= fault_after:
                raise OSError("Injected transaction failure for verification.")
        if not all(_record_matches(repo, record, "after") for record in records):
            raise NyamagiaError("A written file changed before the transaction could commit.")
        journal["status"] = "committed"
        journal["finished"] = now()
        write_atomic(journal_path, json_bytes(journal))
    except BaseException:
        failed = False
        # A replacement can succeed and then raise before Python records its
        # return. Inspect every journal record, not just returned writes.
        for record in reversed(records):
            try:
                _restore_record(repo, record)
            except (OSError, NyamagiaError, ValueError):
                failed = True
        for record in records:
            try:
                if not _record_matches(repo, record, "before"):
                    failed = True
            except (OSError, NyamagiaError):
                failed = True
        journal["status"] = "recovery-required" if failed else "rolled-back"
        journal["finished"] = now()
        write_atomic(journal_path, json_bytes(journal))
        raise
    return journal_rel


def recover(repo, journal_rel, accept):
    path = safe_path(repo, journal_rel)
    if not journal_rel.startswith(f"{CONTROL}/transactions/"):
        raise NyamagiaError("Expected a project transaction journal.")
    with writer_lock(repo, allow_recovery=True):
        # Consent and preconditions must refer to the same state held by the
        # cooperative writer lock, including the journal itself.
        j = read_json(safe_path(repo, journal_rel))
        if digest(canonical(j)) != accept:
            raise NyamagiaError("Review the journal and confirm its current digest.")
        if j.get("status") not in ("prepared", "recovery-required"):
            raise NyamagiaError("This transaction does not require recovery.")
        for r in j["records"]:
            if not (_record_matches(repo, r, "before") or _record_matches(repo, r, "after")):
                raise NyamagiaError(f"External edit prevents restoration: {r['path']}")
            old = base64.b64decode(r["before"], validate=True) if r["before"] is not None else None
            if (digest(old) if old is not None else None) != r["before_hash"]:
                raise NyamagiaError("El backup del journal no coincide con su hash.")
        for r in reversed(j["records"]):
            # Recheck each path immediately before restoring it; a process
            # outside this protocol may still have changed an earlier check.
            _restore_record(repo, r)
        if not all(_record_matches(repo, r, "before") for r in j["records"]):
            raise NyamagiaError("Files changed before recovery could complete; inspect the journal again.")
        j["status"] = "recovered"
        j["finished"] = now()
        write_atomic(path, json_bytes(j))
    return {"status": "recovered", "journal": journal_rel}
