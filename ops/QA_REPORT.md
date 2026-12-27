# Usayd Academy — QA & Verification Report

**Updated:** `2026-12-27`  
**Environment verified:** PHP `8.4.28` CLI, MySQL `8.0.46` (`127.0.0.1:3306`), Redis `7.0.15` (`127.0.0.1:6379`), Node `v22.23.5`, pnpm `12.21.0`, Python `3.12`.

---

## 1. Verified Test Matrix

| Repository / Suite | Command / Scope | Result | Notes |
|---|---|---|---|
| `usayd-api` (default `sync` queue) | PHPUnit full suite (`phpunit.xml` sets `QUEUE_CONNECTION=sync`) | **`199 / 200`** | **1 known failure:** `TransactionalOutboxTest.php:170` (`test_artisan_outbox_worker_command_executes_successfully`). Active fix in API PR `#82`. |
| `usayd-api` (Redis + Outbox) | Redis queue driver + Outbox suite | **`21 / 21`** | Passes with Redis queue isolation. |
| `usayd-web` (unit + build) | Unit tests + production Next.js build | **`59 / 59` + build PASS** | Verified on baseline `b0d4794`. |
| `usayd-delivery` source integrity | `python3 -m unittest discover -s automation -p test_source_integrity.py` | **`5 / 5`** | `0.001s` — immutable source verification. |
| `usayd-delivery` durable lock | `python3 -m unittest discover -s automation -p test_execution_lock.py` | **`8 / 8`** | `0.005s` — bootstrap, HTTP 422 contention, heartbeat/release ownership, active refusal, expiry takeover, released re-acquire, HTTP parser. |
| `usayd-delivery` Jira import scope | `python3 -m unittest discover -s jira -p test_jira_import_scope.py` | **`10 / 10`** | `0.067s` — `682` included, `58` Flutter rows excluded. |
| `usayd-delivery` Jira REST client | `python3 -m unittest discover -s jira -p test_jira_client.py` | **`24 / 24`** | `0.020s` — offline unit tests (plus live `USYD-815` write test verified). |
| `usayd-delivery` preflight | `python3 automation/preflight.py` | **PASS** | `707` ticket files, `33` epics, `707` backlog items, `1183` source files (`1152` original, `31` LF variant), `91` sprints. |
| `usayd-delivery` live overlay | `python3 automation/verify_live_overlay.py` | **PASS** | `62` mapped live issues, `169` screens × `4` source links, consistent counts, empty replay queue. |

---

## 2. Root Cause Note — `TransactionalOutboxTest.php:170`

- **Location:** `usayd-api/tests/Feature/Outbox/TransactionalOutboxTest.php:170` (`test_artisan_outbox_worker_command_executes_successfully`).
- **Environment cause:** `usayd-api/phpunit.xml:34` configures `<env name="QUEUE_CONNECTION" value="sync"/>`.
- **Observed behavior:** The test calls `Queue::fake()` and executes `usayd:outbox-worker --once --limit=10 --queue=notifications`, then asserts `Queue::assertPushed(DispatchOutboxNotificationJob::class, 1)` and `outbox_messages.status = dispatched`. Under default `sync` driver, the command fails in `199/200` runs while Redis + Outbox passes `21/21`.
- **Tracked fix:** API PR `#82` (`fix/outbox-worker-test-queue-isolation`).

---

## 3. Durable Lock Live Smoke Proof (`2026-12-27`)

Executed against `mykholy/usayd-delivery` orphan ref `refs/heads/ops/execution-lock`:

| Step | Commit SHA | Parent SHA | Timestamp (UTC) | Resulting Status |
|---|---|---|---|---|
| `acquire` (`bootstrap`) | `b66b806dfdb23a5d0c931d332601d0d2a6334c7f` | `null` | `2026-12-27T09:28:56Z` | `locked` (`expired: false`) |
| `status --json` | `b66b806dfdb23a5d0c931d332601d0d2a6334c7f` | — | `2026-12-27T09:28:58Z` | `locked` (`expired: false`) |
| `heartbeat` | `6960194d6cb6ef660597f82526200743c6dbba92` | `b66b806dfdb23a5d0c931d332601d0d2a6334c7f` | `2026-12-27T09:29:02Z` | `locked` (TTL extended to `09:34:02Z`) |
| `release` | `d3f6ce43515b3fa18b4d504e6dcf47b1b206f97e` | `6960194d6cb6ef660597f82526200743c6dbba92` | `2026-12-27T09:29:07Z` | `released` (`expired: false`) |

---

## 4. Phase F — Release Verification Checklist (Pre-RC)

- [ ] `usayd-api` full PHPUnit suite passes `200/200` on default config AND Redis+Outbox suite passes `21/21`.
- [ ] `usayd-api` security audit (`composer audit` / `dependency-security`) clean with zero high/critical findings.
- [ ] `usayd-api` `docs/api/implemented.openapi.json` matches all active routes and matches `usayd-web` pinned copy.
- [ ] `usayd-web` lint, typecheck, unit tests, production build, and Playwright/axe E2E green on exact RC SHA.
- [ ] Negative authorization policy tests verified for every new Wave 2 endpoint (cross-account 403/404, unauthenticated 401 RFC 7807).
- [ ] AR (`dir="rtl"`) and EN (`dir="ltr"`) smoke tests pass on live staging with revision identity logged.
- [ ] `usayd-delivery` all CI checks green (`test_source_integrity`, `test_execution_lock`, `test_jira_import_scope`, `test_jira_client`, `preflight`, `verify_live_overlay`).
- [ ] Isolated MySQL/S3 backup restore and rollback drill evidence recorded under `USYD-77`.
- [ ] Secret scan clean across all release branches and PR diffs.
