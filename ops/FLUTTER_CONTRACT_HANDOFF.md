# Usayd Academy — Flutter Mobile Contract Handoff (`0.15.0` Implemented Contract and Gated Roadmap)

**Updated:** `2026-12-28`  
**Audience:** Mobile owner (`mykholy/usayd-flutter`, read-only from full-stack operator; **zero Flutter code changes made**)  
**Authoritative live runtime contract on `main`:** `mykholy/usayd-api` @ `2ee3a1a` — [`docs/api/implemented.openapi.json`](https://github.com/mykholy/usayd-api/blob/2ee3a1a/docs/api/implemented.openapi.json) **`0.15.0`** (`69` operations matching production API routes).

> **Contract governance rule:** Generate and wire mobile HTTP clients **only** from `implemented.openapi.json` (`0.15.0` currently on `main`). Section 3 preserves the historical roadmap; check each operation against the current pinned contract and subsequent pin updates. Unimplemented operations remain behind fixtures; implemented operations are not necessarily approved for live activation. Checkout remains gated by `USYD-812`.

---

## 1. Authentication, Headers & Error Handling (Sanctum Bearer for Native)

- **Auth model:** Sanctum Bearer tokens (`Authorization: Bearer <access_token>`). Do **not** send browser first-party `Origin`/`Referer` or session cookies from native Flutter clients.
- **Token lifecycle:** Store `access_token` and `refresh_token` securely in platform keystore/keychain; serialize refresh calls; on `POST /api/v1/auth/refresh`, atomically replace **both** tokens; clear both on logout.
- **Localization:** Send `Accept-Language: ar` or `en` (language is independent of `market`, currency, and IANA `timezone`).
- **Idempotency:** Send a unique `Idempotency-Key` header on all mutating `POST`/`PATCH` endpoints that accept it.
- **Errors:** Always parse RFC 7807 `application/problem+json` (`status`, stable error code/type, `trace_id`/field errors) — never switch logic on localized `detail` text.
- **Canonical status values:** Subscription active status is uppercase **`ACTIVE`** (`SubscriptionState::Active`). Missing `X-Audit-Reason` / `reason` / `purpose` on `require.reason` routes returns HTTP **`403`** (not `422`).
- **TLS & staging origin:** Candidate staging API host is `https://usayd-api-staging.mavvix.com` (operator-controlled; verify deployed SHA and Cloudflare edge rules before running automated mobile tests). Local Android emulator uses `http://10.0.2.2:8000`.

---

## 2. Implemented & Verified Mobile-Facing Endpoints (`OpenAPI 0.5.0` — Live on `main` @ `7e2d5f1`)

| Domain | Method | Path | Auth | Idempotency / Key Params | Verified Status / Notes |
|---|---|---|---|---|---|
| Health | `GET` | `/api/v1/health` | Public | — | `200` readiness probe |
| Auth | `POST` | `/api/v1/auth/register` | Public | `name`, `email`, `password`; optional `phone`, `locale`, `device_name` | Account status does not imply verified email/phone OTP |
| Auth | `POST` | `/api/v1/auth/login` | Public | `email`, `password`; optional `device_name` | Phase F WF2 `200` × 4 roles; returns token pair |
| Auth | `POST` | `/api/v1/auth/refresh` | Refresh token | `refresh_token`; optional `device_name` | Atomic rotation; replay fails closed |
| Auth | `GET` | `/api/v1/me` (alias `/api/v1/auth/me`) | Bearer | — | `200` own profile; `401` anonymous |
| Auth | `POST` | `/api/v1/auth/logout` | Bearer | optional `all_devices` | Revokes current or all device sessions |
| Regional | `GET` | `/api/v1/public/timezones` | Public | `Accept-Language` | Canonical IANA timezone list |
| Regional | `GET` | `/api/v1/me/preferences` | Bearer | — | Reads own locale/market/timezone |
| Regional | `PATCH` | `/api/v1/me/preferences` | Bearer | `Idempotency-Key` | Updates own regional preferences |
| Catalogue | `GET` | `/api/v1/public/markets` | Public | optional `locale` (`ar`/`en`) | `200` (`422` invalid params); Phase F WF1 verified |
| Catalogue | `GET` | `/api/v1/public/pricing` | Public | optional `locale`, `market`, `program_slug` | `200`; integer minor units + currency |
| Catalogue | `GET` | `/api/v1/programs` | Public | optional `locale`, `page`, `per_page`, `limit`, `level`, `q` | `200`; published programs only |
| Catalogue | `GET` | `/api/v1/programs/{programId}` | Public | path `programId` (ID or slug), optional `locale` | `200` or `404` `application/problem+json` |
| Booking | `GET` | `/api/v1/booking/available-slots` | Bearer | required `from`, `to`; optional `program_id`, `teacher_id`, `limit` | `200` bounded learner availability |
| Booking | `GET` | `/api/v1/bookings` | Bearer | optional `page`, `per_page` | `200` strict own-only isolation (`A=1, B=0`) |
| Booking | `POST` | `/api/v1/bookings` | Bearer | `Idempotency-Key`, JSON body | `201` reserve, `201` exact replay, `409` conflict / missing `ACTIVE` credit |
| Classroom | `POST` | `/api/v1/lessons/{lessonId}/join` | Bearer | `Idempotency-Key` | `200` inside join window (`can_join`), `403` cross-learner |
| Reports | `GET` | `/api/v1/lessons/{lessonId}/report` | Bearer | path `lessonId` | `200` published; `404` hides teacher drafts from learners |
| Reports | `POST` | `/api/v1/lessons/{lessonId}/report` | Bearer | `Idempotency-Key`, JSON body | Teacher only; `201` draft / `200` publish |
| Subscriptions | `GET` | `/api/v1/subscriptions` | Bearer | optional `page`, `per_page` | `200` own-only (`status: "ACTIVE"`) |
| Quotes | `POST` | `/api/v1/me/checkout-quotes` | Bearer | `Idempotency-Key`, JSON body | `200` integer minor-unit breakdown; **`checkout_enabled: false`** |
| Storage | `POST` | `/api/v1/storage/signed-url` | Bearer | JSON body | Short-lived private signed download URL (owner-scoped) |
| Storage | `GET` | `/api/v1/storage/download` | Signed URL | query signature | Private object download (no permanent public URLs) |
| Learning | `GET`/`PUT` | `/api/v1/learning-plans/{learningPlan}` | Bearer | scoped ownership | Existing learning plan read/update |

> Internal/privileged routes (`GET /api/v1/queue/metrics`, `GET/PUT /api/v1/admin/feature-flags`, `POST /api/v1/learning-plans/{learningPlan}/override`) are **not** general learner mobile endpoints.

---

## 3. Historical Additive Roadmap (`0.5.0` → `0.8.0`) and Remaining Gates

The items below are **planned additive contracts** referenced by existing backlog tickets and `architecture/CHAT_CONTRACT.md` (and `openapi.yaml` draft). This table describes the original baseline; the later pin updates below identify promoted operations. The current `0.15.0` artifact controls availability. Do **not** enable production flows simply because an operation is implemented; keep unimplemented operations on fixtures and gated operations disabled until their specific acceptance evidence exists.

| Planned Area | Target Contract Status | Key Candidate Operations / Notes | Related Jira / Gate |
|---|---|---|---|
| **Booking lifecycle extensions** | Draft / Planned | Lesson detail `GET /api/v1/lessons/{lessonId}`, cancel, reschedule request `POST /api/v1/lessons/{lessonId}/reschedule-request`, makeup/extra session | `USYD-360`, `USYD-416`, `USYD-781` |
| **Attendance** | Draft / Planned | Server-recorded participant join/leave heartbeats, completion & no-show determination | `USYD-95` (`ATT` contract) |
| **LiveKit join token** | Gated (`USYD-811`) | Short-lived server-issued LiveKit room token via `POST /api/v1/lessons/{lessonId}/join`; recording remains **OFF** | `USYD-811` (vendor/DPA/PoC) |
| **Lesson reports extensions** | Partial (`0.5.0` live) | Draft/publish live in `0.5.0`; future audio/recitation attachments require S3 + ClamAV sign-off | `USYD-71` (AWS IAM/retention) |
| **Subscriptions & sandbox checkout** | Implemented payment/checkout and renewal operations in `0.15.0`; activation gated (`USYD-812`) | `POST /api/v1/payments/checkout`, `GET /api/v1/payments/{paymentId}`, webhook reconciliation, renew, cancel, refund requests; `checkout_enabled: false` until approved. Remaining slot hold behavior must follow the current contract. | `USYD-368`, `USYD-412`, `USYD-771`, `USYD-773..784`, `USYD-812` |
| **Notifications** | Partial: read/mark-read implemented; remaining push work planned | In-app `GET /api/v1/me/notifications` and mark-read are implemented. Push token registration, quiet hours and zero sensitive previews require separate acceptance. | `USYD-760` |
| **Educational chat threads** | Approved scope, candidate contract (`CHAT_CONTRACT.md` v0.1) | REST: `GET/POST /api/v1/conversations`, `GET /api/v1/conversations/{id}/messages`, `PATCH/DELETE /api/v1/messages/{id}`, `POST /api/v1/messages/{id}/reactions`, `POST /api/v1/messages/{id}/report`, `PATCH /api/v1/conversations/{id}/preferences`, `POST /api/v1/chat/uploads`, `GET /api/v1/chat/attachments/{id}/download`. Socket.IO namespace `/chat` (`chat:send`, `chat:typing`, `chat:delivered`, `chat:read`, `chat:react`, `chat:edit`, `chat:delete`, `presence:update`). **Feature flag OFF** pending tests + safeguarding (`USYD-785`). | `USYD-756`, `USYD-757`, `USYD-768`, `USYD-785`, `USYD-786` |

---

## 4. Safety & Ownership Boundaries
- **Zero live charging / minors / recording:** Keep `checkout_enabled: false`, minors enrollment gated (pending `USYD-809` / guardian consent), and LiveKit recording off (`USYD-811`).
- **Fixtures vs live integration:** Clearly label fixture-backed screens (`sample-data`) vs `0.5.0` live-integrated screens in mobile PRs.
- **No Flutter changes by full-stack operator:** All `50` unresolved `flutter`-labeled Jira issues remain with the mobile owner.
- **Consumer parity follow-up:** Track formal signed OpenAPI artifact release and SDK re-pinning under `USYD-80` and `USYD-743`.

---

## OpenAPI 0.10.0 Pin Update (2026-12-27T16:00Z)

- **Pinned `usayd-api` `main` SHA:** `f65338e4e12fabffc17c94c0f875136d04e7a5f7`
- **Authoritative live contract:** [`docs/api/implemented.openapi.json`](https://github.com/mykholy/usayd-api/blob/f65338e4e12fabffc17c94c0f875136d04e7a5f7/docs/api/implemented.openapi.json) **`0.10.0`** (`59` operations matching routes; `usayd-flutter` untouched).
- **New endpoints available for mobile integration:** booking `cancel`/`reschedule`, `teacher/availability` CRUD, `lessons/{lessonId}/attendance`, `me/checkout` (sandbox flag OFF by default), `subscriptions/{id}/renew|cancel|refund-request`, `me/notifications` & `read`, LiveKit join payload inside `POST /api/v1/lessons/{lessonId}/join` (no `Idempotency-Key` persistence; `recording_enabled: false`), and `/api/v1/admin/*` CRUD.

---

## OpenAPI 0.11.0 Pin Update (2026-12-27T16:28Z)

- **Pinned `usayd-api` `main` & live staging SHA:** `a863e26350b9cebe1d0ce8b0319ef90600c9208f`
- **Authoritative live contract:** [`docs/api/implemented.openapi.json`](https://github.com/mykholy/usayd-api/blob/a863e26350b9cebe1d0ce8b0319ef90600c9208f/docs/api/implemented.openapi.json) **`0.11.0`** (`61` operations matching production routes; SHA256 `2bf0b1257b15ec9cf3c71051628967ae8e39c422174dbc2e204ec6a023592926`; Git blob `9059db303dfda6b4c7d46af3366aec00e4db543f`; Web pinned via `contracts/implemented-v0.11.0.manifest.json`).
- **Staging base URL for Flutter:** `https://usayd-api-staging.mavvix.com/api/v1` (Bearer Sanctum auth; do **not** route native mobile traffic through the Web browser proxy).
- **Newly resolved mobile compatibility aliases (PR `#97`):**
  - `PUT /api/v1/teachers/me/availability` (`USYD-348` → `Done`) — batch 1–20 future UTC slots, `Idempotency-Key`, 409 overlap guard.
  - `POST /api/v1/me/notifications/read` (`USYD-482` → `Done`) — user-scoped bulk mark-read (`ids?: int[]`).
- **Still unsupported / gated:** `POST /api/v1/payments/checkout` (`USYD-367`, gated on `USYD-812`), chat/messaging (`CHAT_CONTRACT.md`), and live video recording (`roomRecord: false`).
- **Flutter repository status:** `mykholy/usayd-flutter` @ `ffb133b` — **strictly untouched (read-only)**.

---

## OpenAPI 0.12.0 Pin Update (`2026-12-28T02:20Z`)

- **Pinned `usayd-api` `main` SHA:** `6172e506245f284121ecc95b93886fc9288a693c` (`OpenAPI 0.12.0`, `62` ops, SHA256 `e3fc87dd17496b263991dd592b2597b57b6396eb71afa663d28641badb537af7`, blob `dc07034f46ff196d433949cd8a0f223dceb23316`).
- **Delta from `0.11.0`:** Added admin-only `GET /api/v1/admin/audit-events` (no breaking changes to learner/teacher mobile endpoints; `usayd-flutter` untouched).

---

## OpenAPI 0.15.0 Final Pin Update (`2026-12-28T16:00Z`)

- **Pinned `usayd-api` `main` SHA:** `2ee3a1a98444e0e70bb9575ecbc7d2844251bb73` (`OpenAPI 0.15.0`, `69` ops, SHA256 `fb8c4988a61a3284b29719b4ef9e1690c41e1b9a465ea256c0cc9b97eeb1876d`, blob `45a7ff00e618b511f48de671641605fe8700a04e`, Web manifest `contracts/implemented-v0.15.0.manifest.json`).
- **Delta from `0.12.0`:** Added payment checkout (`POST /api/v1/payments/checkout`, `GET /api/v1/payments/{paymentId}`), classroom session (`POST /lessons/{id}/join|leave`, `GET /lessons/{id}/participants`), evaluation rubric & draft/published reports (`PUT /lessons/{id}/report-draft`), learner progress (`GET /api/v1/me/progress`, `GET /api/v1/learners/{id}/progress`), subscription renewal/cancel/refund-request, and E.164 phone / age-band validation hardening.
- **Flutter status:** `mykholy/usayd-flutter` — strictly read-only, untouched.




---

## OpenAPI 0.22.0 Pin Update (`2027-01-02T00:48Z`)

- **Pinned `usayd-api` `main` & live staging SHA:** `592b3d08629a39300c6af8d3fef28279cb34a556`
- **Authoritative live contract:** `docs/api/implemented.openapi.json` **`0.22.0`** (**`90` operations, `79` paths**, SHA256 `085b7d752d0f7ebf05ea7bf07265abadd6cd2c82a2a344a4b7c431078587b8a7`).
- **Staging base URL for Flutter:** `https://usayd-api-staging.mavvix.com/api/v1` (Sanctum Bearer auth).
- **Delta from `0.15.0` → `0.22.0`:**
  - `GET /api/v1/lessons/{lessonId}` (`USYD-360` → `Done`, PR `#123`)
  - `GET /api/v1/learning-plans` (`USYD-351` → `Done`, PR `#123`)
  - `POST /api/v1/auth/password/forgot` & `POST /api/v1/auth/password/reset` (non-enumerating `202`, PR `#124`)
  - `GET /api/v1/admin/kpis` (`USYD-387` → `Done`, PR `#127`)
  - 6 Educational Chat REST routes behind `CHAT_ENABLED=false` (`minors_enabled=false`, PRs `#125`, `#126`, `#131`; Socket.IO `/chat` pending under `USYD-757`)
- **Read-only Flutter findings for mobile owner (ZERO Flutter code modified):**
  1. `lib/core/network/models/user_profile.dart:28` parses `id: json['id'] as int`, whereas API contract defines `Profile.id` as string.
  2. `lib/core/config/environment.dart:27,41` references stale host `staging-api.usayd.academy` instead of `https://usayd-api-staging.mavvix.com/api/v1`.
- **Flutter repository status:** `mykholy/usayd-flutter` @ `ffb133be55cb3f1c5fcc19f8df6c780be9065bc4` — strictly read-only, untouched.

---

## OpenAPI 0.23.0 Pin Update (2027-01-02)

- **Latest producer `main`:** `mykholy/usayd-api` @ `1bf7080` (OpenAPI **`0.23.0`**, `81` paths, **`92` operations**, SHA256 `aedb46490eebe48ab42b815b450d1b53b246b24df6d8fd9450634355bc8e31c2`, pinned in `usayd-web/contracts/implemented-v0.23.0.manifest.json`).
- **New operations in `0.23.0` (Admin only — not learner mobile endpoints):**
  - `POST /api/v1/admin/teachers/{teacherId}/verify` (required `reason` / ASCII-safe `X-Audit-Reason`, server-generated UTC `verified_at`, immutable audit event)
  - `POST /api/v1/admin/teachers/{teacherId}/revoke-verification` (clears `verified_at`, hides teacher from public discovery & availability)
- **Educational Chat Realtime Contract (`USYD-757`, PR `#134`):**
  - Canonical Socket.IO namespace `/chat` constants and PII-safe outbox payload (`namespace`, `event`, `client_id`, `sent_at`) added in `App\Modules\Chat\Domain\ChatSocketEventContract` + `ChatSocketAuthorizer`.
  - Feature flags remain strictly **OFF** (`CHAT_ENABLED=false`, `minors_enabled: false`).
- **Read-only `mykholy/usayd-flutter` compatibility findings (`ffb133b` — NOT modified by full-stack operator):**
  1. `lib/core/network/models/user_profile.dart:28` parses `id: json['id'] as int,` — verify compatibility against string-typed `Profile.id` in OpenAPI `0.23.0` / `GET /api/v1/me`.
  2. `lib/core/config/environment.dart:27,41` references `staging-api.usayd.academy` — update in mobile repo to `https://usayd-api-staging.mavvix.com/api/v1` when ready for staging QA.
- **Safety note:** Non-production operator command `php artisan usayd:ensure-staging-admin` (PR `#133`) strictly refuses `production`.
