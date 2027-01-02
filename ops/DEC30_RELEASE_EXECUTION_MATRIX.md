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

# Usayd Academy — December 30, 2026 Accelerated Release Matrix

**Updated:** `2026-12-29` (`usayd-api` `6feb0dd`, `usayd-web` `c69e12e`, `usayd-flutter` `ffb133b` read-only)  
**Target RC:** `2026-12-29 23:59 Africa/Cairo` (`2026-12-29T21:59Z`)  
**Scope:** API **`0.18.0` (`79` ops)** and Web (`c69e12e`, pinned `0.18.0`) merged on `main`. Parity audit (`ops/API_MASTER_INVENTORY.md`, `ops/API_CONTRACT_GAP_MATRIX.csv`, `ops/API_WEB_INTEGRATION_MATRIX.md`) verified **`50`** ops wired in active Web UI, **`11`** unused Web SDK wrappers, **`12`** API ops not yet in Web SDK, **`6`** non-UI/mobile/alias ops, and **`2`** missing approved backend MVP draft ops (`GET /api/v1/lessons/{lessonId}`, `GET /api/v1/learning-plans`). **`28`** known unresolved release-related issues tracked (`24` labeled `launch-dec2026-critical` + `4` additional dependencies: `USYD-78`, `USYD-93`, `USYD-361`, `USYD-367`).

---

## 1. Mutually Exclusive Section 7 Classification (`28` Release Dependencies)

- **A.** Engineering actionable now
- **B.** Implemented but missing acceptance evidence
- **C.** Independent review required
- **D.** Owner approval required
- **E.** External infrastructure or vendor dependency
- **F.** Post-MVP or Flutter-owned

| Key | Repo | Priority | Jira Status | Category | Actual Implementation | Missing Acceptance / Gate |
|---|---|---|---|---|---|---|
| `USYD-64` | All | High | `In Review` | **D** | Release coordination docs, SHA parity, lock | Final owner Go/No-Go sign-off |
| `USYD-65` | Delivery/Web | High | `In Progress` | **D** | Placeholder editorial + live API strips | Owner authentic media (40 slots) |
| `USYD-71` | API | Highest | `In Review` | **E** | `s3_private` + `--object-roundtrip` **PASS** | AWS bucket public block, cross-prefix object deny, retention, key rotation |
| `USYD-77` | API | Highest | `In Review` | **E** | Migrations (`000030`/`000031`), scheduler, Redis 7.4.2, Supervisor | Persistent Forge cron proof, isolated queue job test, staging DB backup/restore |
| `USYD-78` | Delivery | Highest | `In Review` | **C** | All ops docs, lock, runbooks merged | Named cross-team approver sign-off |
| `USYD-80` | API/Web | Highest | `In Review` | **C** | OpenAPI **`0.18.0`** (`79` ops) published, pinned & audited (`API_MASTER_INVENTORY.md`, `API_CONTRACT_GAP_MATRIX.csv`) | Independent review / signed durable artifact |
| `USYD-84` | API | High | `In Progress` | **D** | `IAM_REVIEW.md` + Sanctum live | `USYD-809` legal/minors IAM sign-off |
| `USYD-87` | API | High | `In Progress` | **D** | `GEO_REVIEW.md` + `EG` market live | `USYD-809` market eligibility sign-off |
| `USYD-88` | API | High | `To Do` | **D** | Preferences PATCH live | Blocked by `USYD-84`/`809` PROF approval |
| `USYD-89` | API | High | `In Progress` | **D** | `CURR_REVIEW.md` + 3 programs live | `USYD-810` Quran license sign-off |
| `USYD-90` | API | High | `In Progress` | **D** | `TCHR_REVIEW.md` + CRUD/availability live | `USYD-809`/`810` onboarding sign-off |
| `USYD-92` | API | High | `In Progress` | **D** | Reserve/cancel/reschedule/attendance live | `USYD-809`/`812` full lifecycle sign-off |
| `USYD-93` | API | High | `To Do` | **D** | HS256 JWT (`roomRecord: false`) live | `USYD-811` VIDEO contract approval |
| `USYD-99` | API | High | `In Progress` | **D** | Quote/sandbox/webhook/renew/cancel/refund live | `USYD-812` commercial PAY approval |
| `USYD-112` | Web | High | `In Review` | **C** | `mvp-client.ts` + proxy + live auth **PASS** | Independent review of contract pin & SDK |
| `USYD-119` | Web | High | `In Review` | **C** | Forge auto-deploy + `verify-staging.mjs` **8/8 PASS** | Independent review of staging preview |
| `USYD-361` | API | High | `In Progress` | **E** | JWT endpoint live (`roomRecord: false`) | LiveKit key rotation + `USYD-811` PoC (`USYD-93` dep) |
| `USYD-367` | API | High | `In Progress` | **D** | `/me/checkout` sandbox exists (OFF) | `USYD-812` commercial checkout alias approval |
| `USYD-514` | Web | High | `In Progress` | **D** | Live staging `/` `200`, visual QA **PASS** | `USYD-65`/`810` authentic tagline/media |
| `USYD-515` | Web | High | `In Progress` | **B** | Live `/programs` catalog strip **PASS** on staging | Approved final copy/media (`USYD-65`/`810`/`812`) |
| `USYD-516` | Web | High | `In Progress` | **B** | Live `/programs/[slug]` detail panel (PR #48) | Approved final copy/media (`USYD-65`/`810`) |
| `USYD-528` | Web | High | `In Progress` | **D** | Closed notice safe; `browser-login-form.tsx` built | Gate sign-off to enable live `/login` UI |
| `USYD-809` | Delivery | High | `To Do` | **D** | Documented in Arabic owner register | Legal entity, markets, minors & privacy |
| `USYD-810` | Delivery | High | `To Do` | **D** | Documented in Arabic owner register | Quran license, age modes, tagline, badges |
| `USYD-811` | Delivery | High | `To Do` | **E** | Cloud project exists; keys exposed | Key rotation + DPA + 2-adult LiveKit PoC |
| `USYD-812` | Delivery | High | `To Do` | **D** | Pilot EGP seeded; live charging OFF | Merchant, final prices, VAT & refunds |
| `USYD-813` | Delivery | High | `To Do` | **D** | Audit events immutable & readable via API | Named support rota, SLAs & safeguarding |
| `USYD-814` | API/Web | Highest | `In Review` | **C** | Host-only cookies + Chromium auth E2E **PASS** | Independent review sign-off |

### Exact Reconciled Totals (`28` Release Dependencies)

| Category | Exact Count | Keys |
|---|---:|---|
| **A. Engineering actionable now** | **`0`** | — |
| **B. Implemented, missing acceptance evidence** | **`2`** | `USYD-515`, `USYD-516` |
| **C. Independent review required** | **`5`** | `USYD-78`, `USYD-80`, `USYD-112`, `USYD-119`, `USYD-814` |
| **D. Owner approval required** | **`17`** | `USYD-64`, `USYD-65`, `USYD-84`, `USYD-87`, `USYD-88`, `USYD-89`, `USYD-90`, `USYD-92`, `USYD-93`, `USYD-99`, `USYD-367`, `USYD-514`, `USYD-528`, `USYD-809`, `USYD-810`, `USYD-812`, `USYD-813` |
| **E. External infrastructure / vendor dependency** | **`4`** | `USYD-71`, `USYD-77`, `USYD-361`, `USYD-811` |
| **F. Post-MVP or Flutter-owned** | **`0`** | *(Tracked separately: `50` Flutter-owned + `85+` Post-MVP)* |
| **Total Reconciled** | **`28`** | **`0 + 2 + 5 + 17 + 4 + 0 = 28`** |

---

## 2. Priority Zero — End-to-End Product Journey Classification

| Journey Step | Status Classification |
|---|---|
| **Student:** Registration (`/register` UI) | **Verified on actual staging** (`201`, host-only cookies, `0` 5xx) |
| **Student:** Login / CSRF rotation / Logout (`/api/v1/auth/*`) | **Verified on actual staging** (Chromium `200`/`200`/`401`); `/login` UI stays closed notice per `USYD-528` |
| **Student:** Program list & details (`/programs`, `/programs/[slug]`) | **Verified on actual staging** (AR/EN live catalog, EGP pilot plans) |
| **Student:** Plan selection, teacher availability, booking, cancel/reschedule | **Implemented & deployed** (verified in local 15/15 E2E + mocked Playwright; needs seeded adult QA teacher/slot on staging) |
| **Student:** Sandbox checkout, webhook, subscription activation | **Blocked by external approval** (`checkout_enabled: false` until `USYD-812`; local 15/15 PASS) |
| **Student:** Upcoming lessons, notifications, timezone, lesson detail | **Implemented & deployed** (PR #46 & #48; `/learner` verified live on staging) |
| **Student/Teacher:** Classroom authorization & LiveKit video/audio | **Blocked by external approval** (HS256 JWT `roomRecord: false` verified locally; real 2-adult PoC blocked on key rotation + `USYD-811`) |
| **Teacher:** Availability (`datetime-local`), attendance, draft→publish report | **Implemented & deployed** (verified locally + Playwright/axe `16/16`; needs staging adult QA teacher fixture) |
| **Student:** View published report & progress | **Implemented & deployed** (verified locally + Playwright/axe) |
| **Admin:** Users, teachers, programs, plans, bookings, subscriptions, payments, reports, feature flags, **audit logs (`0.12.0`)** | **Implemented & deployed** (`GET /api/v1/admin/audit-events` added in PR #98; cross-role learner `403/403` verified live on staging) |

---

## 3. Three-Scenario Forecast Through December 30, 2026 (`USYD` Total = `815`)

Baseline: **`138` `Done` / `677` unresolved** (`33` Epics, `644` non-Epics; `50` Flutter-owned read-only; `85+` Post-MVP).

| Scenario | New `Done` | Expected `Done` | Expected Unresolved (`815 - Done`) | Expected `launch-dec2026-critical` Unresolved | Key Requirement |
|---|---:|---:|---:|---:|---|
| **Conservative** | `+3` | **`141`** | **`674`** | `22` | Independent reviews only; no owner/infra sign-offs |
| **Expected** | `+6` | **`144`** | **`671`** | `19` | `C` (`78`, `80`, `112`, `119`, `814`) + `77` closed |
| **Accelerated** | `+16` | **`154`** | **`661`** | `12` | Above + key rotation + `71` + `811`/`93`/`361` PoC + `813` + `515`/`516` |
