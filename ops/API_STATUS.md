# Usayd Academy — API Status & Contract Parity

**Updated:** `2026-12-27`  
**Read-only source inspected:** `mykholy/usayd-api` `main` @ `ddf33a1` (`routes/api.php`, `app/Modules/Learning/Http/Routes/api.php`, `docs/api/implemented.openapi.json`, `openapi.yaml`).

---

## 1. Implemented Routes on `main` (`/api/v1` + alias)

**Published implemented contract:** `docs/api/implemented.openapi.json` — **version `0.3.0`, `19` operations**.  
**Full draft target contract:** `openapi.yaml` — **version `1.2.0-draft`, `110` paths**.

| Method | Path | Route Name | Auth / Middleware | OpenAPI `0.3.0` |
|---|---|---|---|---|
| `GET` | `/api/health` | `api.health` | Public alias | `healthAlias` |
| `GET` | `/api/v1/health` | `api.v1.health` | Public | `health` |
| `GET` | `/api/v1/queue/metrics` | `api.v1.queue.metrics` | `AuthorizeQueueMetrics` | `queueMetrics` |
| `GET` | `/api/v1/storage/download` | `api.v1.storage.download` | Signed URL verification | `download` |
| `GET` | `/api/v1/public/timezones` | `api.v1.public.timezones` | Public | `get__api_v1_public_timezones` |
| `POST` | `/api/v1/auth/register` | `api.v1.auth.register` | Public | `register` |
| `POST` | `/api/v1/auth/login` | `api.v1.auth.login` | Public | `login` |
| `POST` | `/api/v1/auth/refresh` | `api.v1.auth.refresh` | Refresh token family | `refresh` |
| `GET` | `/api/v1/auth/me` | `api.v1.auth.me` | `auth:sanctum`, `ability:access-api`, `account.active` | `authMe` |
| `POST` | `/api/v1/auth/logout` | `api.v1.auth.logout` | `auth:sanctum`, `ability:access-api`, `account.active` | `logout` |
| `GET` | `/api/v1/me` | `api.v1.me` | `auth:sanctum`, `ability:access-api`, `account.active` | `me` |
| `GET` | `/api/v1/me/preferences` | `api.v1.me.preferences` | `auth:sanctum`, `ability:access-api`, `account.active` | `get__api_v1_me_preferences` |
| `PATCH` | `/api/v1/me/preferences` | `api.v1.me.preferences.update` | `auth:sanctum`, `ability:access-api`, `account.active`, `idempotent` | `patch__api_v1_me_preferences` |
| `POST` | `/api/v1/storage/signed-url` | `api.v1.storage.signed-url` | `auth:sanctum`, `ability:access-api`, `account.active` | `createSignedUrl` |
| `GET` | `/api/v1/learning-plans/{learningPlan}` | `api.v1.learning-plans.show` | `auth:sanctum`, `ability:access-api`, `account.active` (Learning module) | `showLearningPlan` |
| `PUT` | `/api/v1/learning-plans/{learningPlan}` | `api.v1.learning-plans.update` | `auth:sanctum`, `ability:access-api`, `account.active` (Learning module) | `updateLearningPlan` |
| `POST` | `/api/v1/learning-plans/{learningPlan}/override` | `api.v1.learning-plans.override` | `auth:sanctum`, `ability:access-api`, `account.active`, `role:academic,admin`, `require.reason` | `overrideLearningPlan` |
| `GET` | `/api/v1/admin/feature-flags` | `api.v1.admin.feature-flags.index` | `auth:sanctum`, `ability:access-api`, `account.active`, `role:admin` | `listFeatureFlags` |
| `PUT` | `/api/v1/admin/feature-flags/{key}` | `api.v1.admin.feature-flags.update` | `auth:sanctum`, `ability:access-api`, `account.active`, `role:admin`, `require.reason` | `updateFeatureFlag` |

> **Test-only harness routes (`app()->environment('local', 'testing')`):**  
> `POST /api/v1/test/idempotent-mutation` and `GET/POST /api/v1/test/errors/*` are strictly disabled outside `local`/`testing` and excluded from `implemented.openapi.json`.

**Parity summary:** `19/19` implemented runtime routes match `docs/api/implemented.openapi.json` (`v0.3.0`). Gap vs `openapi.yaml` (`1.2.0-draft`, `110` paths) is expected and tracked via contract-approval tickets (`USYD-84/87/88/89/90/92/95/99`).

---

## 2. Open API PRs (`16` open as of 2026-12-27)

| PR | Branch | Draft | CI Status | Purpose / Jira |
|---:|---|---|---|---|
| `#82` | `fix/outbox-worker-test-queue-isolation` | No | `api-quality` in progress, `dependency-security` **FAIL**, `independent-ai-review` PASS | Isolate queue driver in outbox worker artisan test |
| `#73` | `fix/USYD-T0025-idempotency-cookie-response` | No | All 3 required checks PASS | Reject non-replayable cookie responses atomically (`USYD-T0025`) |
| `#74` | `feat/USYD-T0038-iam-verification-contract-review` | Yes | All 3 required checks PASS | IAM contract reconciliation (`USYD-84`) |
| `#58` | `feat/USYD-T0053-subscription-lifecycle` | No | All 3 required checks PASS | PAY subscription lifecycle candidate (`USYD-99`) |
| `#77` | `feat/USYD-T0044-teacher-publication-policy` | Yes | All 3 required checks PASS | TCHR publication policy candidate (`USYD-90`) |
| `#62` | `feat/USYD-T0331-own-subscription-query` | Yes | All 3 required checks PASS | Own-subscription query port (`USYD-366`) |
| `#63` | `feat/USYD-T0322-own-booking-query` | Yes | All 3 required checks PASS | Own-booking schedule query port (`USYD-357`) |
| `#64` | `feat/USYD-T0328-published-report-query` | Yes | All 3 required checks PASS | Published lesson report query port (`USYD-363`) |
| `#65` | `feat/USYD-T0323-booking-reservation-action` | Yes | All 3 required checks PASS | Transactional booking reservation port (`USYD-358`) |
| `#66` | `feat/USYD-T0327-report-draft-action` | Yes | All 3 required checks PASS | Scoped teacher report draft action (`USYD-362`) |
| `#70` | `feat/USYD-T0380-available-slots-query` | Yes | All 3 required checks PASS | Bounded learner availability query (`USYD-415`) |
| `#55` | `docs/USYD-T0043-curr-public-contract-candidate` | No | All 3 required checks PASS (`CodeRabbit` NEUTRAL) | CURR public catalogue contract candidate (`USYD-89`) |
| `#52` | `docs/USYD-T0041-geo-contract-candidate` | No | All 3 required checks PASS (`CodeRabbit` NEUTRAL) | GEO market & pricing contract candidate (`USYD-87`) |
| `#79` | `dependabot/composer/laravel/framework-13.48.0` | No | All 3 required checks PASS | Dependency bump |
| `#80` | `dependabot/composer/nunomaduro/collision-8.10.0` | No | All 3 required checks PASS | Dependency bump |
| `#81` | `dependabot/composer/phpunit/phpunit-13.5.4` | No | All 3 required checks PASS | Dependency bump |

---

## 3. Wave 2 Priority MVP Endpoints (Not Yet Wired on `main`)

| Endpoint | Jira | Prerequisite | Candidate PR |
|---|---|---|---|
| `GET /api/v1/public/markets` | `USYD-406` | `USYD-87` GEO approval | `#52` |
| `GET /api/v1/public/pricing` | `USYD-407` | `USYD-87` GEO approval | `#52` |
| `GET /api/v1/programs` | `USYD-344` | `USYD-80`, `USYD-89` CURR approval | `#55` |
| `GET /api/v1/programs/{programId}` | `USYD-345` | `USYD-80`, `USYD-89` CURR approval | `#55` |
| `GET /api/v1/booking/available-slots` | `USYD-415` | `USYD-92` BOOK approval | `#70` |
| `GET /api/v1/bookings` | `USYD-357` | `USYD-92` BOOK approval | `#63` |
| `POST /api/v1/bookings` | `USYD-358` | `USYD-92` BOOK approval + MySQL tx tests | `#65` |
| `POST /api/v1/lessons/{lessonId}/report` | `USYD-362` | Contract & teacher scope policy | `#66` |
| `GET /api/v1/lessons/{lessonId}/report` | `USYD-363` | Contract & learner scope policy | `#64` |
| `GET /api/v1/subscriptions` | `USYD-366` | `USYD-99` PAY approval | `#62`, `#58` |
| `POST /api/v1/me/checkout-quotes` | `USYD-411` | `USYD-99`, `USYD-812` price books | Domain `#61` merged |
