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

# Usayd Academy — API Status & Contract Parity

**Updated:** `2026-12-29`  
**Read-only source inspected:** `mykholy/usayd-api` `main` @ `6feb0ddaf2c0becd001db46fbfb99c84994e5723` (`routes/api.php`, `docs/api/implemented.openapi.json`).

---

## 1. Published Implemented Contract (`main` @ `6feb0dd`)

- **File:** `docs/api/implemented.openapi.json`
- **Version:** **`0.18.0`** (upgraded from `0.3.0` / `0.5.0` / `0.12.0` / `0.15.0`)
- **Surface:** **`79` operations** (`100%` parity verified by `./scripts/check-openapi.sh` and `publish_api_contract.py`)
- **Database migrations:** Reversible MySQL 8.4 migrations (including `000030` classroom evaluation & session events and `000031` active slot unique index)
- **Full draft target contract:** `openapi.yaml` (`1.2.0-draft`, `110` paths).


| Method | Path | Route Name | Auth / Middleware | OpenAPI `0.5.0` |
|---|---|---|---|---|
| `GET` | `/api/health` | `api.health` | Public alias | `healthAlias` |
| `GET` | `/api/v1/health` | `api.v1.health` | Public | `health` |
| `GET` | `/api/v1/queue/metrics` | `api.v1.queue.metrics` | `AuthorizeQueueMetrics` | `queueMetrics` |
| `GET` | `/api/v1/storage/download` | `api.v1.storage.download` | Signed URL verification | `download` |
| `GET` | `/api/v1/public/timezones` | `api.v1.public.timezones` | Public | `get__api_v1_public_timezones` |
| `GET` | `/api/v1/public/markets` | `api.v1.public.markets` | Public (`Catalog`) | `get__api_v1_public_markets` |
| `GET` | `/api/v1/public/pricing` | `api.v1.public.pricing` | Public (`Catalog`) | `get__api_v1_public_pricing` |
| `GET` | `/api/v1/programs` | `api.v1.programs.index` | Public (`Catalog`) | `get__api_v1_programs` |
| `GET` | `/api/v1/programs/{programId}` | `api.v1.programs.show` | Public (`Catalog`, slug or ID) | `get__api_v1_programs__programId` |
| `POST` | `/api/v1/auth/register` | `api.v1.auth.register` | Public | `register` |
| `POST` | `/api/v1/auth/login` | `api.v1.auth.login` | Public | `login` |
| `POST` | `/api/v1/auth/refresh` | `api.v1.auth.refresh` | Refresh token family | `refresh` |
| `GET` | `/api/v1/auth/me` | `api.v1.auth.me` | `auth:sanctum`, `ability:access-api`, `account.active` | `authMe` |
| `POST` | `/api/v1/auth/logout` | `api.v1.auth.logout` | `auth:sanctum`, `ability:access-api`, `account.active` | `logout` |
| `GET` | `/api/v1/me` | `api.v1.me` | `auth:sanctum`, `ability:access-api`, `account.active` | `me` |
| `GET` | `/api/v1/me/preferences` | `api.v1.me.preferences` | `auth:sanctum`, `ability:access-api`, `account.active` | `get__api_v1_me_preferences` |
| `PATCH` | `/api/v1/me/preferences` | `api.v1.me.preferences.update` | `auth:sanctum`, `ability:access-api`, `account.active`, `idempotent` | `patch__api_v1_me_preferences` |
| `GET` | `/api/v1/booking/available-slots` | `api.v1.booking.available-slots` | `auth:sanctum`, `ability:access-api`, `account.active` | `get__api_v1_booking_available_slots` |
| `GET` | `/api/v1/bookings` | `api.v1.bookings.index` | `auth:sanctum`, `ability:access-api`, `account.active` | `get__api_v1_bookings` |
| `POST` | `/api/v1/bookings` | `api.v1.bookings.store` | `auth:sanctum`, `ability:access-api`, `account.active`, `idempotent` | `post__api_v1_bookings` |
| `POST` | `/api/v1/lessons/{lessonId}/join` | `api.v1.lessons.join` | `auth:sanctum`, `ability:access-api`, `account.active`, `idempotent` | `post__api_v1_lessons__lessonId_join` |
| `GET` | `/api/v1/lessons/{lessonId}/report` | `api.v1.lessons.report.show` | `auth:sanctum`, `ability:access-api`, `account.active` | `get__api_v1_lessons__lessonId_report` |
| `POST` | `/api/v1/lessons/{lessonId}/report` | `api.v1.lessons.report.save` | `auth:sanctum`, `ability:access-api`, `account.active`, `idempotent` | `post__api_v1_lessons__lessonId_report` |
| `GET` | `/api/v1/subscriptions` | `api.v1.subscriptions.index` | `auth:sanctum`, `ability:access-api`, `account.active` | `get__api_v1_subscriptions` |
| `POST` | `/api/v1/me/checkout-quotes` | `api.v1.me.checkout-quotes` | `auth:sanctum`, `ability:access-api`, `account.active`, `idempotent` | `post__api_v1_me_checkout_quotes` |
| `POST` | `/api/v1/storage/signed-url` | `api.v1.storage.signed-url` | `auth:sanctum`, `ability:access-api`, `account.active` | `createSignedUrl` |
| `GET` | `/api/v1/learning-plans/{learningPlan}` | `api.v1.learning-plans.show` | `auth:sanctum`, `ability:access-api`, `account.active` (`Learning`) | `showLearningPlan` |
| `PUT` | `/api/v1/learning-plans/{learningPlan}` | `api.v1.learning-plans.update` | `auth:sanctum`, `ability:access-api`, `account.active` (`Learning`) | `updateLearningPlan` |
| `POST` | `/api/v1/learning-plans/{learningPlan}/override` | `api.v1.learning-plans.override` | `auth:sanctum`, `ability:access-api`, `account.active`, `role:academic,admin`, `require.reason` | `overrideLearningPlan` |
| `GET` | `/api/v1/admin/feature-flags` | `api.v1.admin.feature-flags.index` | `auth:sanctum`, `ability:access-api`, `account.active`, `role:admin` | `listFeatureFlags` |
| `PUT` | `/api/v1/admin/feature-flags/{key}` | `api.v1.admin.feature-flags.update` | `auth:sanctum`, `ability:access-api`, `account.active`, `role:admin`, `require.reason` | `updateFeatureFlag` |

> **Test-only harness routes (`local`/`testing` only):** `/api/v1/test/idempotent-mutation` and `/api/v1/test/errors/*` are disabled outside `local`/`testing` and excluded from `implemented.openapi.json`.

---

## 2. Verified Runtime Behavioral Notes (Phase F)
- **Canonical subscription status:** `SubscriptionState::Active->value` is uppercase **`ACTIVE`** (`EloquentSubscriptionReader::lockAndReserveOneCredit` fails closed with HTTP `409` `booking_entitlement_unavailable` for non-`ACTIVE` rows).
- **Mandatory reason enforcement (`require.reason`):** `RequireReasonMetadata` accepts `X-Audit-Reason`, `reason`, or `purpose`, and rejects missing/blank values with **HTTP `403`** (`ApiException::forbidden(__('api.reason_required'))`). Note: earlier drafts expected `422`; live behavior is `403`.
- **Checkout safety lock:** `POST /api/v1/me/checkout-quotes` is read-only integer minor-unit arithmetic and always returns `checkout_enabled: false`.
- **RFC 7807 errors:** Verified `Content-Type: application/problem+json` on missing catalogue resources (`404`).

---

## 3. Open API PRs (`3` Dependabot PRs Only)

| PR | Branch | Title | State |
|---:|---|---|---|
| `#79` | `dependabot/composer/laravel/framework-13.48.0` | `build(deps): bump laravel/framework from 13.46.0 to 13.49.0` | Open (non-draft) |
| `#80` | `dependabot/composer/nunomaduro/collision-8.10.0` | `build(deps-dev): bump nunomaduro/collision from 8.9.6 to 8.10.0` | Open (non-draft) |
| `#81` | `dependabot/composer/phpunit/phpunit-13.5.4` | `build(deps-dev): bump phpunit/phpunit from 13.5.2 to 13.5.5` | Open (non-draft) |

All 18 Wave 1 & Wave 2 feature/security/contract PRs (`#52`, `#55`, `#58`, `#62–66`, `#70`, `#73`, `#74`, `#77`, `#82–87`) are **merged on `main`**.

---

## 4. Remaining Contract Parity Follow-Up
- Re-pin `docs/api/implemented.openapi.json` (`0.5.0`, `27` paths, `31` ops) inside `usayd-web` and publish a signed release artifact under `USYD-80` / `USYD-743`.

---

## OpenAPI 0.10.0 Runtime Update (2026-12-27T16:00Z)

- **Authoritative live revision:** `f65338e4e12fabffc17c94c0f875136d04e7a5f7` (`https://usayd-api-staging.mavvix.com`, `X-Usayd-Revision` verified).
- **Implemented contract:** `docs/api/implemented.openapi.json` **`0.10.0`** (`59` operations matching production routes; `verify_architecture_boundaries.py` 6/6 PASS).
- **Added this session (PRs #89–#95):**
  - Booking lifecycle: `POST /api/v1/bookings/{bookingId}/cancel`, `POST /api/v1/bookings/{bookingId}/reschedule` (migration `000019`).
  - Teacher availability CRUD: `GET/POST /api/v1/teacher/availability`, `DELETE /api/v1/teacher/availability/{slotId}`.
  - Lesson attendance: `GET/POST /api/v1/lessons/{lessonId}/attendance` (migration `000020`, marks booking `completed`).
  - Payments sandbox & lifecycle: `POST /api/v1/me/checkout` (default OFF), `POST /api/v1/webhooks/payments/{provider}` (HMAC-SHA256 + `(provider, event_id)` dedup, migration `000021`), `POST /api/v1/subscriptions/{subscriptionId}/renew|cancel|refund-request`.
  - Classroom LiveKit token: pure-PHP HS256 JWT in `POST /api/v1/lessons/{lessonId}/join` (`recording_enabled: false`, `roomRecord: false`). PR `#95` removed `idempotent` middleware from `join` so ephemeral JWTs are never persisted in `idempotency_keys` (caught by real 15-step E2E).
  - Notifications & reminders: `GET /api/v1/me/notifications`, `POST /api/v1/me/notifications/{notificationId}/read` (migration `000022`), `usayd:send-lesson-reminders`.
  - Admin operations CRUD: `GET /api/v1/admin/users`, `GET/POST/PUT /api/v1/admin/programs`, `GET/POST/PUT /api/v1/admin/pricing-plans`, `GET/POST/PUT /api/v1/admin/teachers`, `GET /api/v1/admin/bookings|subscriptions|payments|reports` (`role:admin`, `require.reason` + `AuditEvent` on mutations).
- **Known unaliased / post-MVP items:** `POST /api/v1/payments/checkout` (`USYD-367`, gated under `USYD-812`), chat/messaging & Fiqh APIs.

---

## OpenAPI 0.11.0 Runtime Update (2026-12-27T16:28Z)

- **Authoritative live revision (staging verified):** `a863e26350b9cebe1d0ce8b0319ef90600c9208f` (`https://usayd-api-staging.mavvix.com/api/v1/health` → `200`, `database: connected`, `redis: connected`).
- **Implemented contract:** `docs/api/implemented.openapi.json` **`0.11.0`** (`61` operations matching production routes; SHA256 `2bf0b1257b15ec9cf3c71051628967ae8e39c422174dbc2e204ec6a023592926`).
- **Added since `0.10.0` (PRs `#96`, `#97`):**
  - **PR `#96` (`b9d7d03`):** Registered Laravel scheduled tasks in `routes/console.php` (`usayd:send-lesson-reminders --minutes=60` every 5 min, `usayd:outbox-worker --once --limit=100` every min, `sanctum:prune-expired --hours=24` daily; all `withoutOverlapping` + `onOneServer`).
  - **PR `#97` (`a863e26`):** Backward-compatible contract aliases `PUT /api/v1/teachers/me/availability` (`USYD-348` → `Done`, batch 1–20 future UTC slots, `lockForUpdate()` 409 overlap guard) and `POST /api/v1/me/notifications/read` (`USYD-482` → `Done`, user-scoped bulk mark-read).
- **Remaining intentionally gated:** `POST /api/v1/payments/checkout` (`USYD-367`, gated on `USYD-812`); `LIVEKIT` recording stays **OFF** (`roomRecord: false`).

---

## OpenAPI 0.12.0 Runtime Update (`2026-12-28T02:20Z`)

- **Authoritative live revision:** `6172e506245f284121ecc95b93886fc9288a693c` (`usayd-api` PR `#98`).
- **Implemented contract:** `docs/api/implemented.openapi.json` **`0.12.0`** (`62` operations matching production routes; SHA256 `e3fc87dd17496b263991dd592b2597b57b6396eb71afa663d28641badb537af7`; Git blob `dc07034f46ff196d433949cd8a0f223dceb23316`).
- **Added:** `GET /api/v1/admin/audit-events` (`role:admin`, paginated immutable `audit_events` reader with `action`, `subject_type`, `actor_id` filters). Web consumer pinned via `contracts/implemented-v0.12.0.manifest.json`.

---

## OpenAPI 0.15.0 Final Runtime Update (`2026-12-28T16:00Z`)

- **Authoritative live revision:** `2ee3a1a98444e0e70bb9575ecbc7d2844251bb73` (`usayd-api` main merge).
- **Implemented contract:** `docs/api/implemented.openapi.json` **`0.15.0`** (`69` operations matching production routes; SHA256 `fb8c4988a61a3284b29719b4ef9e1690c41e1b9a465ea256c0cc9b97eeb1876d`; Git blob `45a7ff00e618b511f48de671641605fe8700a04e`).
- **Added in Swarm PRs (#100–#112):**
  - IAM hardening (`USYD-84`, `120`, `121`, `122`: E.164 phone normalization, MySQL `1062` conflict handling, AgeBand validation policy, timing-safe login enumeration defense).
  - Booking & Teacher availability hardening (`USYD-90`, `92`, `000031` active slot unique index, `DstSafeTimeParser`, real parallel MySQL InnoDB concurrency tests).
  - Payments engineering (`USYD-367`, `368`, `99`: checkout quotes, payment checkout, webhook HMAC-SHA256 replay protection, subscription renewal/cancel/refund-request).
  - Classroom LiveKit sessions & evaluation reports/progress (`USYD-93`, `361`, `490`, `000030` migration, `POST /lessons/{id}/join|leave`, `GET /lessons/{id}/participants`, evaluation rubric & draft/published reports with `expected_revision`, learner progress).

---

## OpenAPI 0.18.0 Parity Audit Update (`2026-12-29`)

- **Authoritative live revision:** `6feb0ddaf2c0becd001db46fbfb99c84994e5723` (`usayd-api` `main`), pinned in `usayd-web` @ `c69e12e4257ed67584c87b8f0e84909ee5301bcf` (`usayd-flutter` @ `ffb133b` strictly read-only).
- **Implemented contract:** `docs/api/implemented.openapi.json` **`0.18.0`** (`79` operations across `70` paths — verified 1:1 against `APP_ENV=production php artisan route:list --json --path=api`).
- **Added since `0.15.0` (Wave 3 PRs `#113`–`#121`):**
  - Security & Flutter parity: `AttachSecurityHeaders` + authz middleware priority fix (`#113`), `predis/predis` `v3.9.0` (`#118`), `ProfileResource` additive fields (`phone`, `country`, `status`, `role`, `is_minor: false`) & `429` dual `retryAfter`/`retry_after` (`#119`).
  - Booking timezone & filters (`#115`): `?timezone=<IANA>` local display fields, `scope=upcoming|past`, `sort=asc|desc`, configurable cancel/reschedule cutoffs.
  - Payments read APIs (`0.16.0`, `#114`): `GET /api/v1/me/payments`, `GET /api/v1/payments/{paymentId}/receipt`, `GET /api/v1/subscriptions/{subscriptionId}/credit-history`; `$hidden = ['idempotency_key']` on `PaymentTransaction`.
  - Admin operational APIs (`0.17.0`, `#120`): `GET /api/v1/admin/summary`, `GET /api/v1/admin/roles`, `PATCH /api/v1/admin/users/{userId}`, `PATCH /api/v1/admin/subscriptions/{subscriptionId}`, `POST /api/v1/admin/payments/{paymentId}/refund-decision` (all `role:admin`, mutations `require.reason` + immutable `AuditEvent`).
  - Public Teacher Discovery (`0.18.0`, `#117`): `GET /api/v1/teachers`, `GET /api/v1/teachers/{teacherId}/availability`.
- **Full Audit Artifacts (`USYD-80`):**
  - Complete `79`-op inventory (19 columns): [API_MASTER_INVENTORY.md](API_MASTER_INVENTORY.md)
  - Complete `122`-op `1.2.0-draft` 9-way gap matrix: [API_CONTRACT_GAP_MATRIX.csv](API_CONTRACT_GAP_MATRIX.csv) (`17` exact match, `13` equivalent, `1` partial, `2` missing backend MVP [`GET /api/v1/lessons/{lessonId}`, `GET /api/v1/learning-plans`], `9` missing frontend, `2` service-to-service, `1` mobile-only, `50` future scope, `27` external approval)
  - API-to-Web UI trace (`50` wired, `11` unused SDK wrappers, `12` missing from Web SDK, `6` non-UI/internal/alias): [API_WEB_INTEGRATION_MATRIX.md](API_WEB_INTEGRATION_MATRIX.md)
