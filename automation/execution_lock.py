#!/usr/bin/env python3
"""Durable cross-VM atomic execution lock backed by GitHub Git Data API.

Uses an orphan branch (default: ``refs/heads/ops/execution-lock``) in
``mykholy/usayd-delivery`` containing a single ``lock.json`` file. Every state
transition creates a blob -> tree -> commit chained to the observed parent SHA
and updates the ref with ``force: false`` (strict compare-and-swap). If two
cloud VMs race on the same parent SHA, GitHub rejects the non-fast-forward
update with HTTP 422 and the losing writer fails closed.

Python 3 standard library only; shells out to the authenticated ``gh api`` CLI.
Never logs tokens, headers, or credentials.
"""

from __future__ import annotations

import argparse
import base64
import json
import re
import subprocess
import sys
import uuid
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Any, Callable

DEFAULT_REPO = "mykholy/usayd-delivery"
DEFAULT_REF = "ops/execution-lock"
DEFAULT_TTL_SECONDS = 900
MAX_TTL_SECONDS = 86400
LOCK_FILENAME = "lock.json"
REQUIRED_LOCK_FIELDS = (
    "owner",
    "session_id",
    "task_key",
    "acquired_at",
    "heartbeat_at",
    "expires_at",
    "ttl_seconds",
    "status",
    "notes",
)
VALID_STATUSES = ("locked", "released")

HTTP_STATUS_LINE_RE = re.compile(r"^HTTP/\S+\s+(\d{3})\b")
HTTP_FALLBACK_RE = re.compile(r"\bHTTP\s+(\d{3})\b")
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
REF_RE = re.compile(r"^[A-Za-z0-9/_.-]+$")


class LockError(RuntimeError):
    """Base error for execution lock operations."""


class LockApiError(LockError):
    """GitHub API error returned while manipulating the lock ref."""

    def __init__(self, status: int, message: str) -> None:
        super().__init__(f"GitHub API HTTP {status}: {message}")
        self.status = status
        self.message = message


class LockContentionError(LockError):
    """Raised when a CAS update loses a race (HTTP 422) or lock is held."""


class LockOwnershipError(LockError):
    """Raised when a caller attempts to heartbeat/release another owner's lock."""


class LockStateError(LockError):
    """Raised when an operation is invalid for the current lock state."""


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def format_utc(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def parse_utc(value: str) -> datetime:
    if not isinstance(value, str) or not value.strip():
        raise LockStateError(f"Invalid UTC timestamp: {value!r}")
    normalized = value.strip()
    if normalized.endswith("Z"):
        normalized = normalized[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(normalized)
    except ValueError as exc:
        raise LockStateError(f"Invalid UTC timestamp: {value!r}") from exc
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def validate_repo(repo: str) -> str:
    cleaned = repo.strip()
    if not REPO_RE.fullmatch(cleaned) or ".." in cleaned:
        raise LockError(f"Invalid repository name: {repo!r}")
    return cleaned


def validate_ref(ref: str) -> str:
    cleaned = ref.strip().removeprefix("refs/heads/")
    if not cleaned or not REF_RE.fullmatch(cleaned) or ".." in cleaned or cleaned.startswith("/") or cleaned.endswith("/"):
        raise LockError(f"Invalid git ref name: {ref!r}")
    return cleaned


def validate_ttl(ttl_seconds: int) -> int:
    if not isinstance(ttl_seconds, int) or ttl_seconds < 1 or ttl_seconds > MAX_TTL_SECONDS:
        raise LockError(f"TTL must be between 1 and {MAX_TTL_SECONDS} seconds, got {ttl_seconds!r}")
    return ttl_seconds


def validate_non_empty(value: str, label: str) -> str:
    cleaned = value.strip()
    if not cleaned:
        raise LockError(f"{label} must be non-empty")
    if any(ord(ch) < 32 for ch in cleaned):
        raise LockError(f"{label} must not contain control characters")
    return cleaned


def validate_lock_payload(data: Any) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise LockStateError("lock.json must be a JSON object")
    missing = [key for key in REQUIRED_LOCK_FIELDS if key not in data]
    if missing:
        raise LockStateError(f"lock.json missing required fields: {', '.join(missing)}")
    if data["status"] not in VALID_STATUSES:
        raise LockStateError(f"lock.json has invalid status: {data['status']!r}")
    return dict(data)


def is_expired(lock_data: dict[str, Any], now: datetime) -> bool:
    if lock_data["status"] != "locked":
        return False
    return parse_utc(lock_data["expires_at"]) < now


def parse_http_response(raw_stdout: str, raw_stderr: str, returncode: int) -> tuple[int, Any]:
    """Parse ``gh api --include`` output without exposing headers or tokens."""
    normalized = raw_stdout.replace("\r\n", "\n")
    parts = normalized.split("\n\n")
    status_code = 0
    body_text = normalized

    # Handle potential proxy/redirect header blocks by scanning leading HTTP blocks.
    idx = 0
    while idx < len(parts):
        first_line = parts[idx].split("\n", 1)[0]
        match = HTTP_STATUS_LINE_RE.match(first_line)
        if match:
            status_code = int(match.group(1))
            idx += 1
        else:
            break
    if idx > 0:
        body_text = "\n\n".join(parts[idx:])

    if status_code == 0:
        match = HTTP_FALLBACK_RE.search(raw_stderr)
        if match:
            status_code = int(match.group(1))
        elif returncode == 0:
            status_code = 200
        else:
            msg = raw_stderr.strip() or "gh api command failed"
            raise LockApiError(0, msg[:300])

    body_stripped = body_text.strip()
    parsed: Any = None
    if body_stripped:
        try:
            parsed = json.loads(body_stripped)
        except json.JSONDecodeError:
            parsed = body_stripped
    return status_code, parsed


ApiCaller = Callable[[str, str, dict[str, Any] | None], tuple[int, Any]]


def default_gh_api_caller(method: str, endpoint: str, payload: dict[str, Any] | None = None) -> tuple[int, Any]:
    """Invoke ``gh api`` with JSON stdin and return ``(http_status, parsed_json)``."""
    cmd = [
        "gh",
        "api",
        "--method",
        method.upper(),
        "-H",
        "Accept: application/vnd.github+json",
        "-H",
        "X-GitHub-Api-Version: 2022-11-28",
        "--include",
        endpoint,
    ]
    input_bytes: bytes | None = None
    if payload is not None:
        cmd.extend(["--input", "-"])
        input_bytes = json.dumps(payload, ensure_ascii=False).encode("utf-8")

    try:
        proc = subprocess.run(
            cmd,
            input=input_bytes,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
            timeout=30,
        )
    except FileNotFoundError as exc:
        raise LockError("gh CLI not found on PATH") from exc
    except subprocess.TimeoutExpired as exc:
        raise LockApiError(0, "gh api timed out") from exc

    stdout = proc.stdout.decode("utf-8", errors="replace")
    stderr = proc.stderr.decode("utf-8", errors="replace")
    return parse_http_response(stdout, stderr, proc.returncode)


def _extract_error_message(body: Any) -> str:
    if isinstance(body, dict):
        msg = body.get("message")
        if isinstance(msg, str) and msg.strip():
            return msg.strip()[:300]
    if isinstance(body, str) and body.strip():
        return body.strip()[:300]
    return "unknown error"


@dataclass(frozen=True)
class LockSnapshot:
    exists: bool
    ref_sha: str | None
    lock: dict[str, Any] | None
    expired: bool


class ExecutionLockClient:
    """Client performing CAS operations on the GitHub-backed execution lock."""

    def __init__(
        self,
        repo: str = DEFAULT_REPO,
        ref: str = DEFAULT_REF,
        *,
        api_caller: ApiCaller | None = None,
        clock: Callable[[], datetime] = utc_now,
    ) -> None:
        self.repo = validate_repo(repo)
        self.ref = validate_ref(ref)
        self._api = api_caller or default_gh_api_caller
        self._clock = clock

    def _call(self, method: str, endpoint: str, payload: dict[str, Any] | None = None) -> tuple[int, Any]:
        return self._api(method, endpoint, payload)

    def _expect(
        self,
        method: str,
        endpoint: str,
        expected_statuses: tuple[int, ...],
        payload: dict[str, Any] | None = None,
    ) -> tuple[int, Any]:
        status, body = self._call(method, endpoint, payload)
        if status not in expected_statuses:
            raise LockApiError(status, _extract_error_message(body))
        return status, body

    def read_snapshot(self) -> LockSnapshot:
        """Read current lock state from the remote ref without mutating anything."""
        status, ref_body = self._call("GET", f"repos/{self.repo}/git/ref/heads/{self.ref}")
        if status == 404:
            return LockSnapshot(exists=False, ref_sha=None, lock=None, expired=False)
        if status != 200:
            raise LockApiError(status, _extract_error_message(ref_body))

        ref_sha = ref_body["object"]["sha"]
        _, commit_body = self._expect("GET", f"repos/{self.repo}/git/commits/{ref_sha}", (200,))
        tree_sha = commit_body["tree"]["sha"]
        _, tree_body = self._expect("GET", f"repos/{self.repo}/git/trees/{tree_sha}", (200,))

        blob_sha = None
        for entry in tree_body.get("tree", []):
            if entry.get("path") == LOCK_FILENAME and entry.get("type") == "blob":
                blob_sha = entry.get("sha")
                break
        if not blob_sha:
            raise LockStateError(f"Ref heads/{self.ref} ({ref_sha}) does not contain {LOCK_FILENAME}")

        _, blob_body = self._expect("GET", f"repos/{self.repo}/git/blobs/{blob_sha}", (200,))
        encoding = blob_body.get("encoding", "")
        raw_content = blob_body.get("content", "")
        if encoding == "base64":
            decoded = base64.b64decode(raw_content).decode("utf-8")
        elif encoding in ("utf-8", ""):
            decoded = raw_content
        else:
            raise LockStateError(f"Unsupported blob encoding: {encoding!r}")

        try:
            lock_data = validate_lock_payload(json.loads(decoded))
        except json.JSONDecodeError as exc:
            raise LockStateError(f"{LOCK_FILENAME} contains invalid JSON") from exc

        return LockSnapshot(
            exists=True,
            ref_sha=ref_sha,
            lock=lock_data,
            expired=is_expired(lock_data, self._clock()),
        )

    def _write_commit(
        self,
        lock_data: dict[str, Any],
        *,
        parent_sha: str | None,
        commit_message: str,
    ) -> str:
        """Create blob -> tree -> commit and atomically create/advance the ref."""
        content = json.dumps(lock_data, indent=2, sort_keys=False) + "\n"
        _, blob_body = self._expect(
            "POST",
            f"repos/{self.repo}/git/blobs",
            (201,),
            payload={"content": content, "encoding": "utf-8"},
        )
        blob_sha = blob_body["sha"]

        _, tree_body = self._expect(
            "POST",
            f"repos/{self.repo}/git/trees",
            (201,),
            payload={
                "tree": [
                    {
                        "path": LOCK_FILENAME,
                        "mode": "100644",
                        "type": "blob",
                        "sha": blob_sha,
                    }
                ]
            },
        )
        tree_sha = tree_body["sha"]

        commit_payload: dict[str, Any] = {
            "message": commit_message,
            "tree": tree_sha,
            "parents": [] if parent_sha is None else [parent_sha],
        }
        _, commit_body = self._expect(
            "POST",
            f"repos/{self.repo}/git/commits",
            (201,),
            payload=commit_payload,
        )
        commit_sha = commit_body["sha"]

        if parent_sha is None:
            status, body = self._call(
                "POST",
                f"repos/{self.repo}/git/refs",
                payload={"ref": f"refs/heads/{self.ref}", "sha": commit_sha},
            )
            if status == 422:
                raise LockContentionError(
                    f"Bootstrap contention on refs/heads/{self.ref} (HTTP 422): {_extract_error_message(body)}"
                )
            if status != 201:
                raise LockApiError(status, _extract_error_message(body))
        else:
            status, body = self._call(
                "PATCH",
                f"repos/{self.repo}/git/refs/heads/{self.ref}",
                payload={"sha": commit_sha, "force": False},
            )
            if status in (409, 422):
                raise LockContentionError(
                    f"Atomic CAS contention on refs/heads/{self.ref} (HTTP {status}): {_extract_error_message(body)}"
                )
            if status != 200:
                raise LockApiError(status, _extract_error_message(body))

        return commit_sha

    def acquire(
        self,
        *,
        owner: str,
        task_key: str,
        session_id: str | None = None,
        ttl_seconds: int = DEFAULT_TTL_SECONDS,
        notes: str = "",
    ) -> dict[str, Any]:
        owner = validate_non_empty(owner, "owner")
        task_key = validate_non_empty(task_key, "task")
        ttl_seconds = validate_ttl(ttl_seconds)
        sid = validate_non_empty(session_id, "session_id") if session_id else str(uuid.uuid4())

        snap = self.read_snapshot()
        if snap.exists and snap.lock is not None and snap.lock["status"] == "locked":
            hint = " (lock is expired; use recover)" if snap.expired else ""
            raise LockContentionError(
                f"Lock is currently held by {snap.lock['owner']} for {snap.lock['task_key']} "
                f"until {snap.lock['expires_at']}{hint}"
            )

        now = self._clock()
        now_s = format_utc(now)
        expires_s = format_utc(now + timedelta(seconds=ttl_seconds))
        lock_data = {
            "owner": owner,
            "session_id": sid,
            "task_key": task_key,
            "acquired_at": now_s,
            "heartbeat_at": now_s,
            "expires_at": expires_s,
            "ttl_seconds": ttl_seconds,
            "status": "locked",
            "notes": notes,
        }
        action = "bootstrap" if not snap.exists else "acquire"
        commit_sha = self._write_commit(
            lock_data,
            parent_sha=snap.ref_sha,
            commit_message=f"lock({action}): {task_key} by {owner}",
        )
        return {
            "action": action,
            "commit_sha": commit_sha,
            "parent_sha": snap.ref_sha,
            "lock": lock_data,
        }

    def heartbeat(
        self,
        *,
        owner: str,
        ttl_seconds: int | None = None,
        notes: str | None = None,
    ) -> dict[str, Any]:
        owner = validate_non_empty(owner, "owner")
        snap = self.read_snapshot()
        if not snap.exists or snap.lock is None:
            raise LockStateError(f"Lock ref heads/{self.ref} does not exist")
        if snap.lock["status"] != "locked":
            raise LockStateError("Cannot heartbeat a released lock")
        if snap.lock["owner"] != owner:
            raise LockOwnershipError(f"Lock is owned by {snap.lock['owner']}, not {owner}")

        now = self._clock()
        effective_ttl = validate_ttl(ttl_seconds) if ttl_seconds is not None else int(snap.lock["ttl_seconds"])
        lock_data = dict(snap.lock)
        lock_data["heartbeat_at"] = format_utc(now)
        lock_data["expires_at"] = format_utc(now + timedelta(seconds=effective_ttl))
        lock_data["ttl_seconds"] = effective_ttl
        if notes is not None:
            lock_data["notes"] = notes

        commit_sha = self._write_commit(
            lock_data,
            parent_sha=snap.ref_sha,
            commit_message=f"lock(heartbeat): {lock_data['task_key']} by {owner}",
        )
        return {
            "action": "heartbeat",
            "commit_sha": commit_sha,
            "parent_sha": snap.ref_sha,
            "lock": lock_data,
        }

    def release(
        self,
        *,
        owner: str,
        notes: str | None = None,
    ) -> dict[str, Any]:
        owner = validate_non_empty(owner, "owner")
        snap = self.read_snapshot()
        if not snap.exists or snap.lock is None:
            raise LockStateError(f"Lock ref heads/{self.ref} does not exist")
        if snap.lock["status"] != "locked":
            raise LockStateError("Lock is already released")
        if snap.lock["owner"] != owner:
            raise LockOwnershipError(f"Lock is owned by {snap.lock['owner']}, not {owner}")

        now_s = format_utc(self._clock())
        lock_data = dict(snap.lock)
        lock_data["heartbeat_at"] = now_s
        lock_data["status"] = "released"
        if notes is not None:
            lock_data["notes"] = notes

        commit_sha = self._write_commit(
            lock_data,
            parent_sha=snap.ref_sha,
            commit_message=f"lock(release): {lock_data['task_key']} by {owner}",
        )
        return {
            "action": "release",
            "commit_sha": commit_sha,
            "parent_sha": snap.ref_sha,
            "lock": lock_data,
        }

    def recover(
        self,
        *,
        owner: str,
        task_key: str,
        session_id: str | None = None,
        ttl_seconds: int = DEFAULT_TTL_SECONDS,
        notes: str = "",
    ) -> dict[str, Any]:
        owner = validate_non_empty(owner, "owner")
        task_key = validate_non_empty(task_key, "task")
        ttl_seconds = validate_ttl(ttl_seconds)
        sid = validate_non_empty(session_id, "session_id") if session_id else str(uuid.uuid4())

        snap = self.read_snapshot()
        if not snap.exists or snap.lock is None or snap.ref_sha is None:
            raise LockStateError(f"Lock ref heads/{self.ref} does not exist; use acquire to bootstrap")

        if snap.lock["status"] == "locked" and not snap.expired:
            raise LockContentionError(
                f"Cannot recover active unexpired lock held by {snap.lock['owner']} "
                f"for {snap.lock['task_key']} until {snap.lock['expires_at']}"
            )

        now = self._clock()
        now_s = format_utc(now)
        expires_s = format_utc(now + timedelta(seconds=ttl_seconds))
        reason = "released" if snap.lock["status"] == "released" else "expired"
        lock_data = {
            "owner": owner,
            "session_id": sid,
            "task_key": task_key,
            "acquired_at": now_s,
            "heartbeat_at": now_s,
            "expires_at": expires_s,
            "ttl_seconds": ttl_seconds,
            "status": "locked",
            "notes": notes,
        }
        commit_sha = self._write_commit(
            lock_data,
            parent_sha=snap.ref_sha,
            commit_message=f"lock(recover-{reason}): {task_key} by {owner} (prev={snap.lock['owner']})",
        )
        return {
            "action": "recover",
            "reason": reason,
            "previous_owner": snap.lock["owner"],
            "commit_sha": commit_sha,
            "parent_sha": snap.ref_sha,
            "lock": lock_data,
        }

    def status(self) -> dict[str, Any]:
        snap = self.read_snapshot()
        return {
            "repo": self.repo,
            "ref": f"refs/heads/{self.ref}",
            "exists": snap.exists,
            "ref_sha": snap.ref_sha,
            "expired": snap.expired,
            "lock": snap.lock,
        }


def build_parser() -> argparse.ArgumentParser:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--repo", default=DEFAULT_REPO, help=f"GitHub owner/repo (default: {DEFAULT_REPO})")
    common.add_argument("--ref", default=DEFAULT_REF, help=f"Branch ref name (default: {DEFAULT_REF})")

    parser = argparse.ArgumentParser(
        description="Durable cross-VM atomic execution lock via GitHub Git Data API.",
        parents=[common],
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_acq = sub.add_parser("acquire", parents=[common], help="Acquire lock (bootstraps orphan ref if missing).")
    p_acq.add_argument("--owner", required=True)
    p_acq.add_argument("--task", required=True)
    p_acq.add_argument("--session-id", default=None)
    p_acq.add_argument("--ttl", type=int, default=DEFAULT_TTL_SECONDS)
    p_acq.add_argument("--notes", default="")

    p_hb = sub.add_parser("heartbeat", parents=[common], help="Renew TTL for an active lock owned by caller.")
    p_hb.add_argument("--owner", required=True)
    p_hb.add_argument("--ttl", type=int, default=None)
    p_hb.add_argument("--notes", default=None)

    p_rel = sub.add_parser("release", parents=[common], help="Release an active lock owned by caller.")
    p_rel.add_argument("--owner", required=True)
    p_rel.add_argument("--notes", default=None)

    p_st = sub.add_parser("status", parents=[common], help="Inspect current remote lock state.")
    p_st.add_argument("--json", action="store_true", help="Emit JSON output.")

    p_rec = sub.add_parser("recover", parents=[common], help="Safely take over a released or expired lock.")
    p_rec.add_argument("--owner", required=True)
    p_rec.add_argument("--task", required=True)
    p_rec.add_argument("--session-id", default=None)
    p_rec.add_argument("--ttl", type=int, default=DEFAULT_TTL_SECONDS)
    p_rec.add_argument("--notes", default="")

    return parser


def _print_status_human(result: dict[str, Any]) -> None:
    if not result["exists"]:
        print(f"UNLOCKED ({result['repo']} {result['ref']} does not exist)")
        return
    lock = result["lock"]
    print(f"repo={result['repo']} ref={result['ref']} ref_sha={result['ref_sha']}")
    print(
        f"status={lock['status']} expired={result['expired']} owner={lock['owner']} "
        f"task={lock['task_key']} session_id={lock['session_id']}"
    )
    print(
        f"acquired_at={lock['acquired_at']} heartbeat_at={lock['heartbeat_at']} "
        f"expires_at={lock['expires_at']} ttl_seconds={lock['ttl_seconds']}"
    )
    if lock.get("notes"):
        print(f"notes={lock['notes']}")


def main(argv: list[str] | None = None, *, api_caller: ApiCaller | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        client = ExecutionLockClient(repo=args.repo, ref=args.ref, api_caller=api_caller)
        if args.command == "acquire":
            res = client.acquire(
                owner=args.owner,
                task_key=args.task,
                session_id=args.session_id,
                ttl_seconds=args.ttl,
                notes=args.notes,
            )
            print(json.dumps(res, indent=2))
        elif args.command == "heartbeat":
            res = client.heartbeat(owner=args.owner, ttl_seconds=args.ttl, notes=args.notes)
            print(json.dumps(res, indent=2))
        elif args.command == "release":
            res = client.release(owner=args.owner, notes=args.notes)
            print(json.dumps(res, indent=2))
        elif args.command == "recover":
            res = client.recover(
                owner=args.owner,
                task_key=args.task,
                session_id=args.session_id,
                ttl_seconds=args.ttl,
                notes=args.notes,
            )
            print(json.dumps(res, indent=2))
        elif args.command == "status":
            res = client.status()
            if args.json:
                print(json.dumps(res, indent=2))
            else:
                _print_status_human(res)
        return 0
    except LockError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
