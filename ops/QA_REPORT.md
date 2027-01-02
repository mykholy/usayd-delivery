## Final Verified Checkpoint (`2027-01-02T00:48Z`)

- **Repositories on `main`:**
  - `mykholy/usayd-api`: `592b3d08629a39300c6af8d3fef28279cb34a556` (OpenAPI **`0.22.0`**, **`90` ops / `79` paths**, SHA256 `085b7d752d0f7ebf05ea7bf07265abadd6cd2c82a2a344a4b7c431078587b8a7`). Merged PRs: `#123` (`GET /lessons/{lessonId}`, `GET /learning-plans`), `#124` (`POST /auth/password/{forgot,reset}`), `#125`–`#126`–`#131` (Educational Chat schema/service/6 REST routes, `CHAT_ENABLED=false`, `minors_enabled=false`), `#127` (`GET /admin/kpis`). Open: Dependabot dev-only `#128`–`#130`.
  - `mykholy/usayd-web`: `7015b12d1d989b1c0c84806ea90881d28e30d3c3` (`0` open PRs). Merged PRs: `#66` (`/admin/{teachers,programs,bookings,finance}`, `708/708` E2E), `#67` (`/learner/{profile,payments,learning-plan}`), `#68` (`AdminShell`, nested KPIs, `/admin/{users,audit,settings}`), `#69` (`/teachers`, `/teachers/[teacherId]`), `#70` (teacher bulk availability & progress), `#71` (`/forgot-password`, `/reset-password`, `/onboarding`), `#72` & `#75` (Educational Chat UI), `#73` (teacher HTML polish & learning plans), `#74` (`/pricing`, `/how-it-works`, `/faq`, `/help`), `#76` (OpenAPI `0.22.0` manifest, `/learner/notifications`).
  - `mykholy/usayd-flutter`: `ffb133be55cb3f1c5fcc19f8df6c780be9065bc4` (**100% read-only / untouched**).
- **Live Forge Staging (`2027-01-02T00:48Z`):**
  - API `https://usayd-api-staging.mavvix.com/api/v1/health` → `HTTP/2 200`, `x-usayd-revision: 592b3d08629a39300c6af8d3fef28279cb34a556`; `GET /api/v1/me` (empty `Accept:`) → `401 application/problem+json`.
  - Web `https://usayd-web-staging.mavvix.com/` → `HTTP/2 200`, `x-usayd-revision: 7015b12d1d989b1c0c84806ea90881d28e30d3c3`; **22/22 routes HTTP 200**; `/login?staging=1` fail-closed (`disabled`).
- **Real Unmocked 27-Step Full-Stack E2E (disposable local MySQL + Redis, dropped after):** **`26/27` automated PASS + Step 10 verified `200` after `verified_at` set** (real finding: admin teacher creation API/UI lacks a `verified_at` verification control). Classroom join `recording_enabled: false`, chat `403 FORBIDDEN`, signed webhook HMAC + replay + bad-sig `401`, RBAC cross-account `403/403`. `17/17` visual QA screenshots captured (`0` `pageerrors`).
- **Paginated Live Jira (`9` pages, post-reconciliation):** **`815` total | `147` Done (+9) | `624` To Do | `23` In Progress | `21` In Review (+5) | `668` unresolved | `30` launch-critical (`24` unresolved)**. Zero Flutter tickets modified; zero owner/legal/safeguarding gates closed.
- **Public Production Verdict:** **`NO-GO`** pending owner/legal/commercial/safeguarding/LiveKit/DPA gates (`USYD-65`, `USYD-809`–`USYD-813`, `USYD-93`).

---

**Visual QA & Real-E2E Follow-Up Findings (`2027-01-02`):**
- `admin-shell.tsx`: Arabic brand label currently reads `منصة وسائد - الإدارة` instead of `أكاديمية أُسَيْد`.
- `teacher-directory.tsx`: Arabic empty-state grammar reads `لم يتم العثور على معلمون مطابقون للبحث.` (should be `معلمين مطابقين`).
- `AdminOperationsController::storeTeacher` / `/admin/teachers`: no UI/API control to set `verified_at`, so newly created teachers stay hidden from `/teachers/{id}/availability` (`404`) until verified.
- Live staging Chrome console check on `/` logged 1 external `404` resource warning (public pages `/programs`, `/pricing`, `/how-it-works`, `/faq`, `/teachers` logged `0` errors).

# Usayd Academy — QA & Release Verification Report (Phase F)

**Phase F tested:** `2026-12-27`  
**Phase F verified commits:** `usayd-api` @ `7e2d5f1`, `usayd-web` @ `5d0fced`, `usayd-delivery` @ `39ce198` (`usayd-flutter` @ `ffb133b` read-only)  
**Phase F environment:** PHP `8.4.28` CLI, MySQL `8.0.46`, Redis `7.0.15`, ClamAV `1.5.5`, Node `v22.23.5`, pnpm `12.21.0`, Python `3.12`.

---

## 1. Automated Verification Matrix

| Repository / Suite | Command / Scope | Result | Notes |
|---|---|---|---|
| `usayd-api` reversible migrations | `migrate:fresh` → `migrate:reset` → `migrate` → `migrate:status` (MySQL) | **`22 / 22` PASS** | All 22 migrations apply, roll back cleanly, and re-apply. |
| `usayd-api` full PHPUnit | `CACHE_STORE=redis QUEUE_CONNECTION=redis REDIS_HOST=127.0.0.1 USAYD_REQUIRE_REDIS_TESTS=1 USAYD_REQUIRE_CLAMAV_TESTS=1 php artisan test` | **`292 passed, 1 skipped, 0 failed`** | `2,830` assertions, `117.15s`. `RealRedisIntegrationTest` PASS; `ClamAvScannerTest` real engine PASS (`0.06s`). Only skip: `RealS3IntegrationTest` (requires isolated S3/MinIO bucket). |
| `usayd-api` style | `./vendor/bin/pint --test` | **PASS** | `288` files clean. |
| `usayd-api` architecture | `python3 scripts/verify_architecture_boundaries.py` | **`6 / 6` PASS** | Zero cross-repo or boundary violations. |
| `usayd-api` DB foundations | `python3 scripts/verify_database_foundations.py` | **PASS** | Strict MySQL 8.4 config, `22` migrations checked, zero PostgreSQL syntax. |
| `usayd-api` concurrency | `python3 scripts/verify_concurrency_harness.py` | **PASS** | `8` harness files + `idempotent` alias verified. |
| `usayd-api` queue lifecycle | `python3 scripts/verify_queue_lifecycle.py` | **PASS** | `12` lifecycle files + Redis/Horizon safety verified. |
| `usayd-api` OpenAPI lint | `./scripts/check-openapi.sh` | **`13 / 13` PASS** | `OpenAPI lint passed: 31 operations match production API routes.` (`0.5.0`, `27` paths). |
| `usayd-web` local suite | `pnpm lint && pnpm typecheck && pnpm test && pnpm build` | **`90 / 90` + build PASS** | Next.js `16.4.6` Turbopack build clean (`12` app routes + `_not-found`, `robots.txt`, `sitemap.xml`). |
| `usayd-web` CI Playwright E2E | GitHub Actions run `52094722089` (`5d0fced`) | **`212 / 212` PASS** | `2.6m`, Chromium headless, `web-quality` `90/90` also green. |
| `usayd-delivery` integrity CI | `test_source_integrity`, `test_execution_lock`, `test_jira_import_scope`, `test_jira_client`, `preflight`, `verify_live_overlay` | **PASS** | Verified on Phase F branch (see PR check). |

---

## 2. Phase F Real Integrated Full-Stack E2E Smoke (`36 / 36` Checks PASS)

Executed against booted `usayd-api` (`127.0.0.1:18080`, MySQL `usayd_api_testing` + Redis) and booted `usayd-web` (`127.0.0.1:13000`, production build) with realistic adult-pilot synthetic fixtures (EG market, published Tajweed program, active pricing plan, adult learners A & B, teacher, admin, open slot inside join window, canonical `ACTIVE` subscription for learner A). No real payments, no production hosts, temporary scripts deleted and DB reset via `migrate:fresh --force` afterward.

| WF | Check | HTTP Status | Result | Key Assertion / Note |
|---:|---|---:|---|---|
| **1** | `GET /api/v1/health` | `200` | PASS | Healthy |
| **1** | `GET /api/v1/public/markets` (AR) | `200` | PASS | `count=1` (`EG` present) |
| **1** | `GET /api/v1/public/pricing?market=EG` (EN) | `200` | PASS | `count=1` |
| **1** | `GET /api/v1/programs` (AR) | `200` | PASS | `count=1` |
| **1** | `GET /api/v1/programs/{slug}` (EN) | `200` | PASS | Published program returned |
| **1** | `GET /api/v1/programs/missing` | `404` | PASS | `Content-Type: application/problem+json` (RFC 7807) |
| **2** | `POST /api/v1/auth/login` (4 roles) | `200` × 4 | PASS | Learner A, Learner B, Teacher, Admin issued tokens |
| **2** | `GET /api/v1/me` (Learner A) | `200` | PASS | Authenticated profile returned |
| **2** | `GET /api/v1/me` (unauthenticated) | `401` | PASS | Denied |
| **2** | `GET /api/v1/admin/feature-flags` (Learner A) | `403` | PASS | Non-admin denied |
| **3** | `GET /api/v1/booking/available-slots` | `200` | PASS | `slots=1` |
| **3** | `POST /api/v1/bookings` (Learner A reserve + `Idempotency-Key`) | `201` | PASS | `booking_id=1` created |
| **3** | `POST /api/v1/bookings` (exact idempotent replay) | `201` | PASS | Returned identical `booking_id=1`, no duplicate |
| **3** | `POST /api/v1/bookings` (Learner B same slot) | `409` | PASS | Conflict enforced atomically |
| **3** | `GET /api/v1/bookings` (isolation) | `200` | PASS | Learner A=`1`, Learner B=`0` |
| **4** | `POST /api/v1/lessons/{id}/join` (Learner A inside window) | `200` | PASS | `can_join=true` |
| **4** | `POST /api/v1/lessons/{id}/join` (Learner B denied) | `403` | PASS | Cross-learner denied |
| **5** | `POST /api/v1/lessons/{id}/report` (Teacher draft) | `201` | PASS | Draft created |
| **5** | `GET /api/v1/lessons/{id}/report` (Learner A draft hidden) | `404` | PASS | Private draft concealed |
| **5** | `POST /api/v1/lessons/{id}/report` (Teacher publish) | `200` | PASS | `status=published` |
| **5** | `GET /api/v1/lessons/{id}/report` (Learner A published view) | `200` | PASS | Published report visible |
| **6** | `GET /api/v1/subscriptions` (own-only isolation) | `200` | PASS | Learner A=`1`, Learner B=`0` |
| **6** | `POST /api/v1/me/checkout-quotes` | `200` | PASS | `subtotal_minor=120000`, `discount=10000`, `tax=15400`, `total_minor=125400`, `checkout_enabled=false` |
| **7** | `GET /api/v1/admin/feature-flags` (Admin) | `200` | PASS | Flag visible |
| **7** | `GET /api/v1/queue/metrics` (Admin) | `200` | PASS | Metrics readable |
| **7** | `PUT /api/v1/admin/feature-flags/{key}` (no reason) | `403` | PASS | Rejected by `RequireReasonMetadata` (`403` forbidden, not `422`) |
| **7** | `PUT /api/v1/admin/feature-flags/{key}` (with `X-Audit-Reason`) | `200` | PASS | Flag updated + `AuditEvent` written |
| **7** | `PUT /api/v1/admin/feature-flags/{key}` (restore original) | `200` | PASS | Restored + `AuditEvent` written (`2` `feature_flag.updated` rows verified) |
| **8** | `WEB SSR /` | `200` | PASS | `noindex=true` (closed preview) |
| **8** | `WEB SSR /login` | `200` | PASS | `noindex=true` |
| **8** | `WEB SSR /programs` | `200` | PASS | `noindex=true` |
| **8** | `WEB SSR /learner` | `200` | PASS | `noindex=true` |
| **8** | `WEB SSR /learner/bookings` | `200` | PASS | `noindex=true` |
| **8** | `WEB SSR /learner/subscription` | `200` | PASS | `noindex=true` |
| **8** | `WEB SSR /teacher` | `200` | PASS | `noindex=true` |
| **8** | `WEB SSR /admin` | `200` | PASS | `noindex=true` |

---

## 3. Notable Findings During Phase F
1. **Canonical subscription status enforcement:** First smoke run used lowercase `'active'` for the seeded subscription row and correctly received HTTP `409` (`booking_entitlement_unavailable`). Updating the synthetic fixture to canonical `SubscriptionState::Active->value` (`'ACTIVE'`) passed atomically. Keep `'ACTIVE'` uppercase in all seeds/fixtures.
2. **Missing audit reason HTTP code:** `RequireReasonMetadata` returns HTTP **`403`** (`ApiException::forbidden`) when `X-Audit-Reason` / `reason` / `purpose` is omitted (not `422`). Documented in `ops/API_STATUS.md`.
3. **Closed-preview `noindex`:** All 8 SSR routes (including `/`, `/login`, `/programs`) currently emit `noindex`, keeping staging unindexed until public launch authorization.
4. **Remaining test gap:** `RealS3IntegrationTest` requires an isolated CI S3/MinIO bucket and remains skipped locally (`USYD-71`).

---

## 4. Cleanup Verification
- Both temporary smoke servers (`127.0.0.1:18080`, `127.0.0.1:13000`) stopped and ports verified free.
- Temporary `/tmp/phase_f_*` files deleted.
- `usayd_api_testing` reset cleanly with `php artisan migrate:fresh --force`.
- Working trees verified spotless on `main` across `usayd-api`, `usayd-web`, and `usayd-flutter`.

---

## 15-Step Real E2E, Staging Verification & Local Restore Drill (2026-12-27T16:00Z)

### Live Staging Verification
- API `https://usayd-api-staging.mavvix.com`: HTTP `200`, `X-Usayd-Revision: f65338e4e12fabffc17c94c0f875136d04e7a5f7`, `database: connected`, `redis: connected`.
- Web `https://usayd-web-staging.mavvix.com`: HTTP `200`, `X-Usayd-Revision: 2ae0d7ba7777b09f349a4540cfcf4d53ff9339b9`, `verify-staging.mjs --expected-sha 2ae0d7ba7777b09f349a4540cfcf4d53ff9339b9` **8/8 PASS**, `robots.txt` `Disallow: /`.

### Complete 15-Step Real E2E Acceptance (Local Booted API + MySQL 8 + Redis 7 + Pilot Seed)
1. `[01] PASS` Student registration (`HTTP 201`)
2. `[02] PASS` Login 4 roles (`HTTP 200/200/200/200`)
3. `[03] PASS` Program & plan selection (`markets=1, programs=3, plan=eg-arabic-monthly`)
4. `[04] PASS` Sandbox checkout (`HTTP 201, tx=1`)
5. `[05] PASS` Signed payment webhook + dedup (`bad=401, ok=200, replay=200`)
6. `[06] PASS` Subscription activation (`HTTP 200, status=ACTIVE`)
7. `[07] PASS` Teacher availability & slot discovery (`created=201/201/201, listed=3`)
8. `[08] PASS` Booking confirm/replay/conflict (`create=201, replay=201, conflict=409`)
9. `[09] PASS` Join meeting w/ LiveKit HS256 JWT (`student=200, teacher=200, other=403, roomRecord=False`) — caught & fixed HTTP 500 idempotency bug in PR `#95`!
10. `[10] PASS` Attendance & completion (`mark=201, learner_get=200`)
11. `[11] PASS` Teacher report draft → publish (`draft=201, draft_hidden=404, publish=200`)
12. `[12] PASS` Student views published report (`HTTP 200`)
13. `[13] PASS` Reschedule & cancel booking (`resched=200, cancel=200`)
14. `[14] PASS` Subscription renew/refund/cancel (`renew=200, refund=200, cancel=200`)
15. `[15] PASS` Admin RBAC, audit reason & reminders (`non_admin=403, no_reason=403, payments=200, flags=200, unread=1`)

### Isolated Local MySQL Backup & Restore Rehearsal
- `mysqldump` → `usayd_api_restore_verify` → `tables: 28/28`, `triggers: 2/2`, `users: 4/4` → dropped restore DB & deleted dump file (local-only rehearsal; operator must repeat against staging DB per runbook).

---

## Final Categorized Evidence Summary (2026-12-27T16:28Z)

| Evidence Category | Scope / Target | Status | Details |
|---|---|---|---|
| **Unit Tests** | `usayd-web` (`100/100`), `usayd-api` OpenAPI (`13/13`), arch boundaries (`6/6`), Pint | **PASS** | `first-party-proxy.test.mjs`, `mvp-client` & smoke tests green; `publish_api_contract.py` PASS (`0.11.0`, SHA256 `2bf0b125...`). |
| **Local Integration** | `usayd-api` PR `#96` scheduler (`3/3` Redis), PR `#97` contract aliases (`5/5` Redis, 46 assertions), 15-step local E2E, local MySQL restore (`28/28` tables) | **PASS** | MySQL `8.0.46` + Redis `7.0.15`; `schedule:list` verified 3 tasks with `withoutOverlapping` + `onOneServer`. |
| **Mocked Browser** | `usayd-web` Playwright + `axe-core` (`programs-preview.spec.ts` + `live-catalog-strip.spec.ts`: `12/12` PASS) | **PASS** | AR/EN, light/dark, desktop + mobile, 0 axe violations. |
| **Real Staging API** | `https://usayd-api-staging.mavvix.com` (`a863e26350b9cebe1d0ce8b0319ef90600c9208f`) & Web proxy `https://usayd-web-staging.mavvix.com` (`a83bb5d4fe7d758adda92b07d85c77c6b2e92bf3`) | **PASS** | `2026-12-27T16:34:16Z`: `/up` `200`, `/api/v1/health` `200` (DB+Redis connected), AR/EN `/programs` (3 tracks), `/public/markets` (`EG`), `/public/pricing` (3 EGP plans), proxy `/sanctum/csrf-cookie` `204` (`Cache-Control: no-store`, 2 `Set-Cookie`), proxy `/api/v1/public/markets|programs|pricing` `200`. |
| **Real Staging Smoke (HTTP)** | `verify-staging.mjs --expected-sha a83bb5d4fe7d758adda92b07d85c77c6b2e92bf3` | **PASS (`8/8`)** | `2026-12-27T16:34:15Z`: `/`, `/login`, `/programs`, 3 track details, `/robots.txt` (`Disallow: /`), `/sitemap.xml`. |
| **Real Staging Browser Auth E2E** | Host-only cookies + register/relogin/logout/reload/RBAC via Chromium on `https://usayd-web-staging.mavvix.com` | **PASS (`2026-12-28T00:46:19Z`)** | `register 201`, host-only cookies verified (`domain=usayd-web-staging.mavvix.com`, `secure=true`, session `httpOnly=true`, `SameSite=Lax`), `me 200` (`roles=["learner"]`, `tz=Africa/Cairo`), `/learner` reload `200`, cross-role admin `403/403`, CSRF-rotated relogin `200` → `logout 200` → `me 401`, invalid credentials `401`, **0 5xx**. (`/login` remains closed-preview notice per `USYD-528`.) |
| **Live Staging Visual QA** | Full-page Chromium screenshots (`home_ar_1440/390`, `programs_ar_1440/390`, `programs_en_1440`, `learner_en_1440`, `login_en_1440`, `register_en_1440`) | **PASS** | Crisp Parchment/Night layout, live pilot catalog strip renders 3 EGP cards (`950.00`/`1000.00`/`1200.00 EGP`), 0 horizontal overflow at `390px` & `1440px`, clean authenticated learner dashboard. |
| **Real Staging S3 Roundtrip** | `php artisan usayd:verify-staging-storage --object-roundtrip` (owner run on `shobeklobek`) | **PASS** | Staging listing + synthetic object write/read/encryption/cleanup PASS; production/root listing denied. Bucket public-access block, object-level cross-prefix deny, retention & key rotation still open (`USYD-71`). |
| **External Vendor / Infra** | LiveKit key rotation + 2-adult PoC (`USYD-811`), persistent Forge cron confirmation + synthetic queue job + staging DB backup/restore (`USYD-77`) | **BLOCKED (Owner/Ops)** | Redis `7.4.2` active & Supervisor `worker-1278621` RUNNING (`0` failed jobs); outbox `847.19 ms` (`2026-12-27T18:58:02Z`). LiveKit recording stays OFF. |
| **Live Unauth `401` Fix (`PR #99`)** | `/api/v1/me`, `/api/v1/admin/users`, `/api/v1/admin/audit-events`, proxy `/api/v1/admin/audit-events` without `Accept: application/json` | **PASS (`2026-12-28T02:26:08Z`)** | Caught real staging HTTP `500` (`Route [login] not defined`), fixed in `bootstrap/app.php`, verified all 4 probes now return **`401`**. |
| **Live Program Detail (`PR #48`)** | Chromium `https://usayd-web-staging.mavvix.com/programs/quran-memorization` (`12eece9`) | **PASS (`2026-12-28T02:26:08Z`)** | `verify-staging.mjs` `8/8` PASS; `LiveProgramDetailPanel` visible showing `1200.00 EGP / monthly` (`Pilot — charging off`); screenshot `program_detail_en_1440.png` visually inspected. |


---

## Swarm exact-commit CI evidence (2026-12-28)

- API `2ee3a1a98444e0e70bb9575ecbc7d2844251bb73`: [API CI](https://github.com/mykholy/usayd-api/actions/runs/52341230314) and [supply-chain security](https://github.com/mykholy/usayd-api/actions/runs/52341230588) succeeded. The pinned implemented contract is `0.15.0` / 69 operations.
- Web `92d006487bedc02aab502285ba60a20b565d6615`: [Web CI](https://github.com/mykholy/usayd-web/actions/runs/52339987715) succeeded on push.
- These runs do not reattribute the historical Phase F local matrix or demonstrate real two-adult LiveKit PoC, production checkout, or production cutover. Refer to the dated release matrix and live overlay for remaining gates.

---

## OpenAPI 0.18.0 API-Web-Flutter Parity Audit (2026-12-29)

- **Audited `origin/main` SHAs:** `usayd-api` @ `6feb0ddaf2c0becd001db46fbfb99c84994e5723` (`OpenAPI 0.18.0`, `79` ops across `70` paths, 1:1 verified against `APP_ENV=production php artisan route:list --json --path=api`), `usayd-web` @ `c69e12e4257ed67584c87b8f0e84909ee5301bcf` (pinned `0.18.0`), `usayd-flutter` @ `ffb133be55cb3f1c5fcc19f8df6c780be9065bc4` (**100% strictly read-only**).
- **Draft Contract Reconciliation (`openapi.yaml` `1.2.0-draft`, `122` ops):** `17` Implemented exact match, `13` Implemented equivalent, `1` Implemented partially, `2` Missing backend implementation (`GET /api/v1/lessons/{lessonId}`, `GET /api/v1/learning-plans`), `9` Missing frontend implementation, `2` Service-to-service only, `1` Mobile-only, `50` Future approved scope, `27` Requires external approval (`17+13+1+2+9+2+1+50+27 = 122`).
- **Web Actual UI Trace (`79` implemented ops):** `50` wired in active UI components, `11` wrapped in Web SDK (`mvp-client.ts` / `browser-session.ts` / `read-client.ts`) but unused in UI, `12` live in API `0.18.0` but missing from Web SDK/UI, `6` justified non-UI/mobile/alias exceptions (`50+11+12+6 = 79`).
- **Flutter Read-Only Parity Findings:** Backend PR `#119` shipped additive `ProfileResource` fields (`phone`, `country`, `status`, `role`, `is_minor: false`) and dual `retryAfter`/`retry_after` on `429`. Two mobile-side issues remain for the Flutter owner: `lib/core/network/models/user_profile.dart:28` (`json['id'] as int` vs API `string`) and `lib/core/config/environment.dart:41` (`staging-api.usayd.academy` vs `usayd-api-staging.mavvix.com`).
- **Artifacts:** `ops/API_MASTER_INVENTORY.md`, `ops/API_CONTRACT_GAP_MATRIX.csv`, `ops/API_WEB_INTEGRATION_MATRIX.md`.

