#!/usr/bin/env python3
"""Offline unit tests for automation/execution_lock.py."""

from __future__ import annotations

import base64
import hashlib
import json
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

AUTO_DIR = Path(__file__).resolve().parent
if str(AUTO_DIR) not in sys.path:
    sys.path.insert(0, str(AUTO_DIR))

import execution_lock as el  # noqa: E402


class FakeGitDataServer:
    """In-memory GitHub Git Data API simulator with strict non-fast-forward CAS."""

    def __init__(self, repo: str = el.DEFAULT_REPO, ref: str = el.DEFAULT_REF) -> None:
        self.repo = repo
        self.ref = ref
        self.blobs: dict[str, dict[str, Any]] = {}
        self.trees: dict[str, dict[str, Any]] = {}
        self.commits: dict[str, dict[str, Any]] = {}
        self.refs: dict[str, str] = {}
        self._seq = 0
        self.inject_patch_status: int | None = None
        self.inject_post_ref_status: int | None = None

    def _sha(self, tag: str, data: Any) -> str:
        self._seq += 1
        raw = json.dumps({"tag": tag, "seq": self._seq, "data": data}, sort_keys=True).encode("utf-8")
        return hashlib.sha1(raw).hexdigest()

    def __call__(self, method: str, endpoint: str, payload: dict[str, Any] | None = None) -> tuple[int, Any]:
        method = method.upper()
        prefix = f"repos/{self.repo}/git/"
        if not endpoint.startswith(prefix):
            return 404, {"message": f"Unexpected endpoint: {endpoint}"}
        path = endpoint[len(prefix):]

        if method == "GET" and path.startswith("ref/heads/"):
            ref_name = path[len("ref/heads/"):]
            sha = self.refs.get(ref_name)
            if not sha:
                return 404, {"message": "Not Found"}
            return 200, {"ref": f"refs/heads/{ref_name}", "object": {"sha": sha, "type": "commit"}}

        if method == "POST" and path == "refs":
            if self.inject_post_ref_status is not None:
                code = self.inject_post_ref_status
                self.inject_post_ref_status = None
                return code, {"message": "Reference already exists"}
            assert payload is not None
            ref_name = payload["ref"].removeprefix("refs/heads/")
            if ref_name in self.refs:
                return 422, {"message": "Reference already exists"}
            self.refs[ref_name] = payload["sha"]
            return 201, {"ref": f"refs/heads/{ref_name}", "object": {"sha": payload["sha"], "type": "commit"}}

        if method == "PATCH" and path.startswith("refs/heads/"):
            if self.inject_patch_status is not None:
                code = self.inject_patch_status
                self.inject_patch_status = None
                return code, {"message": "Update is not a fast forward"}
            assert payload is not None
            ref_name = path[len("refs/heads/"):]
            if ref_name not in self.refs:
                return 422, {"message": "Reference does not exist"}
            new_sha = payload["sha"]
            force = bool(payload.get("force", False))
            current_sha = self.refs[ref_name]
            commit = self.commits.get(new_sha)
            if not force and (commit is None or current_sha not in commit["parents"]):
                return 422, {"message": "Update is not a fast forward"}
            self.refs[ref_name] = new_sha
            return 200, {"ref": f"refs/heads/{ref_name}", "object": {"sha": new_sha, "type": "commit"}}

        if method == "POST" and path == "blobs":
            assert payload is not None
            sha = self._sha("blob", payload)
            encoded = base64.b64encode(payload["content"].encode("utf-8")).decode("ascii")
            self.blobs[sha] = {"sha": sha, "encoding": "base64", "content": encoded}
            return 201, {"sha": sha}

        if method == "GET" and path.startswith("blobs/"):
            sha = path[len("blobs/"):]
            if sha not in self.blobs:
                return 404, {"message": "Blob not found"}
            return 200, self.blobs[sha]

        if method == "POST" and path == "trees":
            assert payload is not None
            sha = self._sha("tree", payload)
            self.trees[sha] = {"sha": sha, "tree": payload["tree"]}
            return 201, {"sha": sha}

        if method == "GET" and path.startswith("trees/"):
            sha = path[len("trees/"):]
            if sha not in self.trees:
                return 404, {"message": "Tree not found"}
            return 200, self.trees[sha]

        if method == "POST" and path == "commits":
            assert payload is not None
            sha = self._sha("commit", payload)
            self.commits[sha] = {
                "sha": sha,
                "message": payload["message"],
                "tree": {"sha": payload["tree"]},
                "parents": list(payload.get("parents", [])),
            }
            return 201, self.commits[sha]

        if method == "GET" and path.startswith("commits/"):
            sha = path[len("commits/"):]
            if sha not in self.commits:
                return 404, {"message": "Commit not found"}
            return 200, self.commits[sha]

        return 404, {"message": f"Unhandled {method} {path}"}


class ExecutionLockTests(unittest.TestCase):
    def setUp(self) -> None:
        self.now = datetime(2026, 12, 27, 10, 0, 0, tzinfo=timezone.utc)
        self.server = FakeGitDataServer()
        self.client = el.ExecutionLockClient(
            api_caller=self.server,
            clock=lambda: self.now,
        )

    def _advance(self, seconds: int) -> None:
        self.now = self.now + timedelta(seconds=seconds)

    def test_bootstrap_acquire_creates_orphan_root_commit(self) -> None:
        st0 = self.client.status()
        self.assertFalse(st0["exists"])
        self.assertIsNone(st0["lock"])

        res = self.client.acquire(
            owner="worker-3",
            task_key="USYD-814",
            session_id="sess-001",
            ttl_seconds=600,
            notes="bootstrap test",
        )
        self.assertEqual(res["action"], "bootstrap")
        self.assertIsNone(res["parent_sha"])
        commit = self.server.commits[res["commit_sha"]]
        self.assertEqual(commit["parents"], [])

        lock = res["lock"]
        for key in el.REQUIRED_LOCK_FIELDS:
            self.assertIn(key, lock)
        self.assertEqual(lock["status"], "locked")
        self.assertEqual(lock["owner"], "worker-3")
        self.assertEqual(lock["session_id"], "sess-001")
        self.assertEqual(lock["acquired_at"], "2026-12-27T10:00:00Z")
        self.assertEqual(lock["expires_at"], "2026-12-27T10:10:00Z")

        st1 = self.client.status()
        self.assertTrue(st1["exists"])
        self.assertFalse(st1["expired"])
        self.assertEqual(st1["ref_sha"], res["commit_sha"])

    def test_contention_http_422_fails_closed(self) -> None:
        # Bootstrap race returns 422
        self.server.inject_post_ref_status = 422
        with self.assertRaises(el.LockContentionError) as ctx:
            self.client.acquire(owner="worker-a", task_key="USYD-77", ttl_seconds=300)
        self.assertIn("422", str(ctx.exception))

        # Acquire cleanly, release, then simulate concurrent PATCH 422 race
        self.client.acquire(owner="worker-a", task_key="USYD-77", ttl_seconds=300)
        self.client.release(owner="worker-a")
        self.server.inject_patch_status = 422
        with self.assertRaises(el.LockContentionError) as ctx2:
            self.client.acquire(owner="worker-b", task_key="USYD-78", ttl_seconds=300)
        self.assertIn("422", str(ctx2.exception))

        # Active lock held also fails closed on acquire
        self.client.acquire(owner="worker-b", task_key="USYD-78", ttl_seconds=300)
        with self.assertRaises(el.LockContentionError):
            self.client.acquire(owner="worker-c", task_key="USYD-79", ttl_seconds=300)

    def test_heartbeat_verifies_ownership_and_extends_ttl(self) -> None:
        acq = self.client.acquire(owner="worker-1", task_key="USYD-80", ttl_seconds=300)
        self._advance(120)

        with self.assertRaises(el.LockOwnershipError):
            self.client.heartbeat(owner="worker-2")

        hb = self.client.heartbeat(owner="worker-1", ttl_seconds=600, notes="still running")
        self.assertEqual(hb["parent_sha"], acq["commit_sha"])
        self.assertEqual(hb["lock"]["heartbeat_at"], "2026-12-27T10:02:00Z")
        self.assertEqual(hb["lock"]["expires_at"], "2026-12-27T10:12:00Z")
        self.assertEqual(hb["lock"]["ttl_seconds"], 600)
        self.assertEqual(hb["lock"]["notes"], "still running")
        self.assertEqual(hb["lock"]["acquired_at"], "2026-12-27T10:00:00Z")

    def test_release_verifies_ownership_and_marks_released(self) -> None:
        acq = self.client.acquire(owner="worker-1", task_key="USYD-71", ttl_seconds=300)
        with self.assertRaises(el.LockOwnershipError):
            self.client.release(owner="imposter")

        self._advance(60)
        rel = self.client.release(owner="worker-1", notes="done cleanly")
        self.assertEqual(rel["parent_sha"], acq["commit_sha"])
        self.assertEqual(rel["lock"]["status"], "released")
        self.assertEqual(rel["lock"]["notes"], "done cleanly")

        with self.assertRaises(el.LockStateError):
            self.client.heartbeat(owner="worker-1")
        with self.assertRaises(el.LockStateError):
            self.client.release(owner="worker-1")

    def test_recover_refuses_active_unexpired_lock(self) -> None:
        self.client.acquire(owner="worker-1", task_key="USYD-814", ttl_seconds=600)
        self._advance(599)
        with self.assertRaises(el.LockContentionError):
            self.client.recover(owner="worker-2", task_key="USYD-814", ttl_seconds=300)

    def test_recover_succeeds_after_expiry_and_chains_parent_sha(self) -> None:
        acq = self.client.acquire(owner="worker-1", task_key="USYD-814", ttl_seconds=300)
        self._advance(301)

        st = self.client.status()
        self.assertTrue(st["expired"])

        # acquire refuses expired lock without explicit recover
        with self.assertRaises(el.LockContentionError) as ctx:
            self.client.acquire(owner="worker-2", task_key="USYD-814", ttl_seconds=300)
        self.assertIn("recover", str(ctx.exception))

        rec = self.client.recover(
            owner="worker-2",
            task_key="USYD-77",
            session_id="sess-rec",
            ttl_seconds=900,
            notes="expired takeover",
        )
        self.assertEqual(rec["action"], "recover")
        self.assertEqual(rec["reason"], "expired")
        self.assertEqual(rec["previous_owner"], "worker-1")
        self.assertEqual(rec["parent_sha"], acq["commit_sha"])
        self.assertEqual(self.server.commits[rec["commit_sha"]]["parents"], [acq["commit_sha"]])
        self.assertEqual(rec["lock"]["owner"], "worker-2")
        self.assertEqual(rec["lock"]["status"], "locked")

    def test_released_lock_reacquire_and_recover(self) -> None:
        acq1 = self.client.acquire(owner="worker-1", task_key="USYD-64", ttl_seconds=300)
        rel1 = self.client.release(owner="worker-1")
        acq2 = self.client.acquire(owner="worker-2", task_key="USYD-65", ttl_seconds=300)
        self.assertEqual(acq2["action"], "acquire")
        self.assertEqual(acq2["parent_sha"], rel1["commit_sha"])
        self.assertEqual(self.server.commits[acq2["commit_sha"]]["parents"], [rel1["commit_sha"]])
        self.assertNotEqual(acq1["commit_sha"], acq2["commit_sha"])

        rel2 = self.client.release(owner="worker-2")
        rec = self.client.recover(owner="worker-3", task_key="USYD-66", ttl_seconds=300)
        self.assertEqual(rec["reason"], "released")
        self.assertEqual(rec["parent_sha"], rel2["commit_sha"])

    def test_parse_http_response(self) -> None:
        raw = "HTTP/2.0 422 Unprocessable Entity\r\nContent-Type: application/json\r\n\r\n{\"message\":\"Update is not a fast forward\"}"
        status, body = el.parse_http_response(raw, "gh: Unprocessable Entity (HTTP 422)", 1)
        self.assertEqual(status, 422)
        self.assertEqual(body["message"], "Update is not a fast forward")


if __name__ == "__main__":
    unittest.main()
