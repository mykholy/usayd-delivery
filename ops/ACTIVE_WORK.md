# Usayd Academy — Active Work (Wave 1)

**Updated:** `2026-12-27`  
**Cross-VM Atomic Lock Ref:** `mykholy/usayd-delivery` → `refs/heads/ops/execution-lock` (managed via `automation/execution_lock.py`, Git Data API CAS `force: false`).  
**Isolation rule:** One repo per worker; `usayd-flutter` and `source_original/` are strictly immutable in this wave.

---

## 1. Wave 1 Parallel Worker Assignments

| Worker | Role | Writable Repo | Active Branch / PRs | Scope |
|---|---|---|---|---|
| **Worker 1** | Backend PR Recovery & Outbox Fix | `mykholy/usayd-api` | `fix/outbox-worker-test-queue-isolation` (PR `#82`), open recovery queue `#73`, `#74`, `#58`, `#77`, `#62–66`, `#70`, `#55`, `#52`, Dependabot `#79–81` | Isolate queue driver in `TransactionalOutboxTest.php:170` (`199/200` → `200/200` default sync); inspect & resolve CI/review blockers on open API PRs; keep contracts versioned. |
| **Worker 2** | Web PR Recovery | `mykholy/usayd-web` | Open recovery queue `#38` (`USYD-814`), `#11` (`USYD-112`), `#35` (`USYD-528`), `#34` (`USYD-632`) | Verify all 4 open Web PRs against `main`, keep `#38` & `#34` CI green, prepare `#35` retargeting once `#11` receives required security review & merges. |
| **Worker 3** | Delivery Ops, Durable Lock & Reconciliation | `mykholy/usayd-delivery` (+ `/home/antigravity/env-setup.sh`) | `ops/autonomous-release-system` | Build & smoke-test `automation/execution_lock.py` + `automation/test_execution_lock.py`; wire into CI; create 8 `ops/` documents from live Jira/GitHub data; add non-blocking Jira verify to `env-setup.sh`. |

---

## 2. Durable Cross-VM Execution Lock Protocol

- **Ref:** `refs/heads/ops/execution-lock` (orphan branch containing only `lock.json`).
- **Tool:** `automation/execution_lock.py` (Python 3 stdlib only, calling `gh api`).
- **Commands:** `acquire`, `heartbeat`, `release`, `status [--json]`, `recover`.
- **Contention guarantee:** Every mutation chains a commit to the observed parent SHA and runs `PATCH /repos/mykholy/usayd-delivery/git/refs/heads/ops/execution-lock` with `force: false`. Racing cloud VMs fail closed with HTTP 422.
- **Wave 1 live smoke proof (2026-12-27):**
  - `bootstrap` (`acquire`): `b66b806dfdb23a5d0c931d332601d0d2a6334c7f` (`parent_sha: null`)
  - `heartbeat`: `6960194d6cb6ef660597f82526200743c6dbba92` (`parent_sha: b66b806dfdb23a5d0c931d332601d0d2a6334c7f`)
  - `release`: `d3f6ce43515b3fa18b4d504e6dcf47b1b206f97e` (`parent_sha: 6960194d6cb6ef660597f82526200743c6dbba92`, `status: released`)

---

## 3. Wave 2 Preview (Post-Wave 1 Merge & Contract Approval)

1. **API runtime endpoints (conditional on `USYD-80`, `USYD-87`, `USYD-89`, `USYD-92` approvals):**
   - `GET /api/v1/public/markets` (`USYD-406`) & `GET /api/v1/public/pricing` (`USYD-407`)
   - `GET /api/v1/programs` (`USYD-344`) & `GET /api/v1/programs/{programId}` (`USYD-345`)
   - Wire booking/availability/report/subscription DB adapters & HTTP routes for `#62–66`, `#70` (`USYD-357/358/362/363/366/415`) with MySQL 8.4 transactional & negative policy tests.
2. **Web live integration (conditional on `#11`, `#38`, and Wave 2 API endpoints):**
   - Retarget & merge `#35` (`USYD-528` login form) onto `main`.
   - Connect `UX-PUBLIC-001/002/003` (`USYD-514/515/516`) to live catalogue endpoints while keeping unapproved slots gated.
   - Connect learner schedule/booking/report/quote panels (`USYD-537/538/539/541/574/632`) to verified staging API.
3. **Contract publication & parity (`USYD-80`, `USYD-743`):**
   - Regenerate `docs/api/implemented.openapi.json` for every merged endpoint and re-pin in `usayd-web`.
4. **Release candidate verification (`2026-12-29 23:59 Africa/Cairo`):**
   - Full staging smoke (AR/EN), browser cookie/CSRF E2E, rollback drill, and owner Go/No-Go packet.
