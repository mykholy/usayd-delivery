# Usayd Academy — QA & Release Verification Report (Phase F)

**Updated:** `2026-12-27`  
**Verified commits:** `usayd-api` @ `7e2d5f1`, `usayd-web` @ `5d0fced`, `usayd-delivery` @ `39ce198` (`usayd-flutter` @ `ffb133b` read-only)  
**Environment:** PHP `8.4.28` CLI, MySQL `8.0.46` (`127.0.0.1:3306`, `usayd_api_testing`), Redis `7.0.15` (`127.0.0.1:6379`), ClamAV `1.5.5`, Node `v22.23.5`, pnpm `12.21.0`, Python `3.12`.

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
