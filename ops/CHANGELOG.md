# Usayd Academy — Operations Changelog

Chronological log of verified engineering, infrastructure, and governance milestones.

---

## 2026-12-27 — Wave 1 Ops Bootstrap, Durable Lock & Live Reconciliation
- **Durable cross-VM execution lock implemented:** Added `automation/execution_lock.py` (Python 3 stdlib, GitHub Git Data API CAS `force: false` on orphan ref `refs/heads/ops/execution-lock`) and `automation/test_execution_lock.py` (`8/8` offline unit tests). Wired into `.github/workflows/delivery-validation.yml`.
- **Live lock smoke cycle passed:**
  - `bootstrap`: `b66b806dfdb23a5d0c931d332601d0d2a6334c7f`
  - `heartbeat`: `6960194d6cb6ef660597f82526200743c6dbba92`
  - `release`: `d3f6ce43515b3fa18b4d504e6dcf47b1b206f97e`
- **Live Jira reconciliation completed (read-only):** Confirmed `815` total issues (`USYD-1..815`, `0` missing keys), `98` Done, `717` unresolved (`33` Epics + `684` non-Epics), `56` active (`44` In Progress + `12` In Review), `50` Flutter read-only unresolved, `30` `launch-dec2026-critical`, and `5` unresolved Highest (`USYD-71/77/78/80/814`).
- **8 operational state docs created under `ops/`:** `PROJECT_STATUS.md`, `EXECUTION_QUEUE.md`, `ACTIVE_WORK.md`, `BLOCKERS.md`, `LAUNCH_CHECKLIST.md`, `API_STATUS.md`, `QA_REPORT.md`, `CHANGELOG.md`.
- **`env-setup.sh` updated:** Added non-blocking Jira Cloud Network Secret connectivity check (prints zero credentials).
- **Wave 1 parallel recovery started:** Worker 1 opened `usayd-api` PR `#82` (`fix/outbox-worker-test-queue-isolation`); Worker 2 advancing `usayd-web` PRs `#38/#11/#35/#34`.
- **Jira integration test verified live:** `USYD-815` (`[USYD-INT-TEST] Jira Cloud REST API Integration Verification`) confirmed `Done`.
- **Delivery PR `#33` merged:** `e562522` (`chore(jira): add reusable Jira Cloud REST v3 client, tests, and docs`, `24/24` unit tests).
- **Remote VM toolchain verified:** PHP `8.4.28` CLI, MySQL `8.0.46`, Redis `7.0.15`, Node `v22.23.5`, pnpm `12.21.0`.

## 2026-12-24 — Security Patches & Open PR Refresh
- **`usayd-api` PR `#78` merged (`ddf33a1`):** Patched December 24 Composer security regressions.
- **`usayd-api` PR `#76` merged (`0b476b8`):** Patched six Symfony components to `8.1.15`.
- **`usayd-web` PR `#38` opened (draft):** `USYD-814` fail-closed staging session ingress candidate (all 4 CI checks green).

## 2026-12-16 — Session Isolation Verification & Stacked Web Recovery
- **`usayd-api` PR `#75` merged (`2146a04`):** Verified two real HTTP sessions and account isolation.
- **`usayd-api` PR `#71` merged (`342b51a`):** Implemented `v0.3.0` quickstart docs for Web and Flutter.

## 2026-12-13 — Core Journey Slices & Staging Evidence Record
- **`usayd-web` PR `#37` merged (`b0d4794`):** Isolated bilingual booking-time selection (`USYD-538`).
- **`usayd-web` PR `#36` merged (`f4796ec`):** Closed staging login preview (`USYD-528`/`USYD-119`).
- **`usayd-api` PR `#61` merged (`95d7e50`):** Quote arithmetic domain logic.
- **`usayd-delivery` PR `#29`–`#32` merged:** Staging evidence record, booking/report follow-up, Dec 15 launch checkpoint.

## 2026-12-07 — Staging Recovery & Curl Contract Verification
- Deployed `usayd-api` `0927a2ff` (`14/14` migrations Ran); `curl` 10-check AR/EN contract PASS; Cloudflare returned 403 for `urllib` (`Ray a6645f437c631e37-AMS`).
- Administrative S00/S01 closeout completed (`USYD-64/65/71` carried forward).

## 2026-12-06 — Owner Decision Split & Release Gates `USYD-809..813`
- Delivery `#6` & `#10` merged; five specialist/owner pre-launch gates (`USYD-809..813`) created and linked.
- `usayd-api` `v0.3.0` (`19` ops) pinned in `usayd-web`; `USYD-114` (axe/Playwright) and `USYD-117` (data display) transitioned `Done`.

## 2026-12-05 — Approved Educational Chat & Subscription Scope
- Reconciled Jira `USYD-756..784` (and safeguarding `USYD-785` / Flutter integration `USYD-786`) without duplicating or re-importing original CSV rows.
