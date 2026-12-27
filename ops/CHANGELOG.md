# Usayd Academy — Operations Changelog

Chronological log of verified engineering, infrastructure, and governance milestones.

---

## 2026-12-27 — Phase F Full-Stack QA, Release Verification & Ops Sync
- **Cross-VM execution lock acquired:** `12e3b5c16fb0cfe59ffc204b75e2f41a506bf650` (owner `phase-f-qa-worker`, task `USYD-64`, TTL `1800s`); released after PR merge.
- **ClamAV `1.5.5` installed & verified:** `ClamAvScannerTest::test_real_engine_accepts_clean_and_rejects_synthetic_signature` PASS (`0.06s`).
- **`usayd-api` `main` @ `7e2d5f1` verified:**
  - `22/22` reversible MySQL migrations (`migrate:fresh` → `migrate:reset` → `migrate`) PASS.
  - Full PHPUnit suite (MySQL + Redis + ClamAV): **`292 passed, 1 skipped (RealS3IntegrationTest), 0 failed` (`2,830` assertions, `117.15s`)**.
  - Pint (`288` files), architecture boundaries (`6/6`), DB foundations, concurrency harness, queue lifecycle, and OpenAPI lint (`13/13`, `31` operations, `27` paths, `0.5.0`) PASS.
- **`usayd-web` `main` @ `5d0fced` verified:**
  - `pnpm lint && pnpm typecheck && pnpm test && pnpm build` PASS (`90/90` unit tests, Next.js `16.4.6` Turbopack build).
  - CI Playwright E2E green (`212/212` passed, GitHub Actions run `52094722089`).
- **Integrated Full-Stack E2E Smoke (`36/36` checks PASS):**
  - Booted `usayd-api` (`127.0.0.1:18080`) + `usayd-web` (`127.0.0.1:13000`) against real MySQL + Redis; verified all 8 workflows (catalogue AR/EN + RFC 7807 `404`, 4-role auth & isolation, atomic booking + idempotent replay + `409` conflict, join window `200`/`403`, report draft privacy `404` → publish `200`, subscriptions & quote arithmetic with `checkout_enabled: false`, admin feature flags with `403` missing-reason guard + `AuditEvent` persistence, and 8 Web SSR routes `200` + `noindex`).
  - Documented canonical `SubscriptionState::Active` (`ACTIVE` uppercase) and `RequireReasonMetadata` (`403` forbidden on missing reason).
  - Both temporary servers stopped, temp files removed, `usayd_api_testing` reset clean, and `usayd-api`/`usayd-web`/`usayd-flutter` confirmed spotless on `main`.
- **Live Jira count re-verified:** `815` total (`98` Done, `717` unresolved, `56` active, `50` Flutter read-only unresolved, `30` `launch-dec2026-critical`, `5` unresolved Highest).
- **All 8 `ops/*.md` docs updated** with complete 26-PR log (`2026-12-27`), OpenAPI `0.5.0`, Phase F results table, and Go/No-Go matrix.

## 2026-12-27 — Wave 2 Runtime Integration (API + Web)
- **`usayd-api` (`4` PRs):** `#85` (`0cf1014`), `#84` (`982322d`) Catalog schema + public markets/pricing/programs runtime; `#86` (`4fe5844`), `#87` (`7e2d5f1`) Core MVP migrations, Eloquent adapters, booking/join/reports/subscriptions/quote API `v0.5.0`.
- **`usayd-web` (`2` PRs):** `#39` (`5839ea9`) typed MVP API client & learner portal; `#40` (`5d0fced`) teacher portal, report editor & admin operations console.

## 2026-12-27 — Wave 1 PR Recovery, Security Patches & Durable Lock
- **`usayd-api` (`14` PRs):** `#83` (`11eef7d`) Carbon/Predis security patches, `#82` (`949c1b1`) outbox test queue isolation, `#73` (`0baf7c2`), `#74` (`0e0b641`), `#58` (`0d3b83c`), `#77` (`223fdd5`), `#62` (`47d99e9`), `#63` (`63a6fb0`), `#64` (`5e6019d`), `#65` (`f45d268`), `#66` (`e137fa4`), `#70` (`22dcbfe`), `#55` (`c941d6f`), `#52` (`01ba6c6`).
- **`usayd-web` (`4` PRs):** `#34` (`fd5b09d`), `#11` (`77395dc`), `#38` (`4879863`), `#35` (`ed3559d`).
- **`usayd-delivery` (`2` PRs):** `#33` (`e562522`) Jira Cloud REST v3 client; `#34` (`39ce198`) durable cross-VM execution lock + initial 8 `ops/*.md` docs.
- **Live lock smoke cycle passed:** `b66b806` (`acquire`) → `6960194` (`heartbeat`) → `d3f6ce4` (`release`).

## 2026-12-24 — Security Patches & Open PR Refresh
- **`usayd-api` PR `#78` merged (`ddf33a1`):** Patched December 24 Composer security regressions.
- **`usayd-api` PR `#76` merged (`0b476b8`):** Patched six Symfony components to `8.1.15`.

## 2026-12-16 — Session Isolation Verification
- **`usayd-api` PR `#75` merged (`2146a04`):** Verified two real HTTP sessions and account isolation.
- **`usayd-api` PR `#71` merged (`342b51a`):** Implemented `v0.3.0` quickstart docs for Web and Flutter.

## 2026-12-13 — Core Journey Slices & Staging Evidence Record
- **`usayd-web` PR `#37` (`b0d4794`) & `#36` (`f4796ec`) merged; `usayd-api` `#61` (`95d7e50`) merged; `usayd-delivery` `#29`–`#32` merged.**

## 2026-12-07 — Staging Recovery & Curl Contract Verification
- Deployed `usayd-api` `0927a2ff` (`14/14` migrations Ran); `curl` 10-check AR/EN contract PASS; Cloudflare returned 403 for `urllib` (`Ray a6645f437c631e37-AMS`).

## 2026-12-06 — Owner Decision Split & Release Gates `USYD-809..813`
- Delivery `#6` & `#10` merged; five specialist/owner pre-launch gates (`USYD-809..813`) created and linked.

## 2026-12-05 — Approved Educational Chat & Subscription Scope
- Reconciled Jira `USYD-756..784` (and safeguarding `USYD-785` / Flutter integration `USYD-786`) without duplicating or re-importing original CSV rows.

---

## 2026-12-27 — Autonomous MVP Recovery & Release (2026-12-27T16:00Z)

- **API (`usayd-api` → `f65338e4e12fabffc17c94c0f875136d04e7a5f7`):** Merged `#88`, `#80`, `#81`, `#79` (Dependabot `laravel/framework` 13.49), `#89` (cancel/reschedule), `#90` (availability/attendance), `#91` (sandbox checkout/webhooks/subscription lifecycle), `#92` (LiveKit HS256 JWT, `roomRecord: false`), `#93` (notifications/reminders), `#94` (admin CRUD), `#95` (fix HTTP 500 on `/lessons/{id}/join` with `Idempotency-Key`).
- **Web (`usayd-web` → `2ae0d7ba7777b09f349a4540cfcf4d53ff9339b9`):** Merged `#41` (revision header + `/register`), `#42` (student/teacher journeys on OpenAPI `0.6.0`–`0.10.0`), `#43` (tabbed admin operations console).
- **Delivery (`usayd-delivery`):** Merged `#36` + this checkpoint.
- **Jira:** Reopened `USYD-361`; transitioned 10 verified tickets to `Done` (`132 Done / 683 unresolved / 24 launch-critical`); moved 3 partial tickets to `In Progress`.
