# Usayd Academy — Project Status

**Verified baseline:** `2026-12-27` (Phase F full-stack release verification + live Jira Cloud REST v3 + GitHub CLI inspection)  
**Target release candidate (RC):** `2026-12-29 23:59 Africa/Cairo` (`21:59 UTC`)  
**Repositories (independent, non-monorepo):**
- `mykholy/usayd-api` — `main` @ `7e2d5f1` (`OpenAPI 0.5.0`, `27` paths, `31` operations, `22` migrations, `18` PRs merged `2026-12-27`)
- `mykholy/usayd-web` — `main` @ `5d0fced` (`12` App Router routes + `_not-found` + `robots.txt` + `sitemap.xml`, `6` PRs merged `2026-12-27`)
- `mykholy/usayd-delivery` — `main` @ `39ce198` (cross-VM lock `refs/heads/ops/execution-lock`, `8` `ops/*.md` docs, `2` PRs merged `2026-12-27`)
- `mykholy/usayd-flutter` — `main` @ `ffb133b` (read-only; owned by mobile owner, untouched)

---

## 1. Exact Jira Reconciliation (Live Query `2026-12-27`)

Live query against `project = USYD ORDER BY key ASC` returned **815 issues** (`USYD-1` through `USYD-815`, **0 missing keys**).

| Cohort | Key Range | Count | Breakdown |
|---|---|---:|---|
| Original spec import | `USYD-1` .. `USYD-740` | `740` | `33` Epics + `101` Tasks + `606` Stories (**`707`** non-Epic tasks/stories + `33` Epics) |
| Post-import additions | `USYD-741` .. `USYD-815` | `75` | `41` Tasks + `34` Subtasks |
| **Total live issues** | `USYD-1` .. `USYD-815` | **`815`** | `33` Epics, `142` Tasks, `606` Stories, `34` Subtasks |

### Live Status & Scope Totals (`2026-12-27`)

| Metric | Count | Notes |
|---|---:|---|
| **Done** | **`98`** | Includes `13/18` Highest-priority tasks and `USYD-815` Jira integration test |
| **Unresolved (`!= Done`)** | **`717`** | `815 - 98 = 717` = `33` Epics + `684` non-Epics |
| — `To Do` | `661` | Includes `33` Epics and `5` owner/external gates `USYD-809..813` |
| — `In Progress` | `44` | Part of the `56` active issues |
| — `In Review` | `12` | Part of the `56` active issues |
| **Active (`In Progress` + `In Review`)** | **`56`** | `44` In Progress + `12` In Review |
| **Flutter read-only (unresolved)** | **`50`** | Exact `flutter` label (mobile owner scope; untouched) |
| **`launch-dec2026-critical` label** | **`30`** | `5` In Review, `15` In Progress, `10` To Do |
| **Highest priority (unresolved)** | **`5`** | Out of `18` total Highest (`13` Done) |

> **Jira transition discipline:** Live Jira statuses above are intentionally unchanged pending owner/operator sign-off and real staging deployment proof. Engineering verification evidence is recorded in `ops/QA_REPORT.md` and `ops/API_STATUS.md`.

---

## 2. Phase F Go / No-Go Decision Matrix (`2026-12-27`)

| Area | Status | Evidence / Remaining Gate |
|---|---|---|
| **MVP Engineering (API + Web)** | **GO (Verified)** | `usayd-api` `7e2d5f1`: `292 passed, 1 skipped (RealS3), 0 failed`, `2,830` assertions (MySQL + Redis + ClamAV 1.5.5), `22/22` reversible migrations, OpenAPI `0.5.0` (`27` paths / `31` ops). `usayd-web` `5d0fced`: lint/typecheck/build PASS, `90/90` unit tests, `212/212` CI Playwright E2E. Integrated Phase F E2E: **`36/36` HTTP checks PASS** across all 8 workflows. |
| **Dependabot Maintenance (`usayd-api`)** | **Open (Non-blocking)** | PRs `#79` (`laravel/framework`), `#80` (`nunomaduro/collision`), `#81` (`phpunit/phpunit`) remain open for scheduled review. |
| **Real Staging Deployment & Recovery** | **NO-GO (Operator Gate)** | `USYD-64`, `USYD-77`, `USYD-814`: requires real staging deploy matching `main`, Cloudflare edge rule diagnosis (`urllib` 403), first-party cookie/CSRF browser proof on staging host, and isolated DB/S3 restore & rollback drill. |
| **Storage Privacy / AWS IAM** | **NO-GO (External Gate)** | `USYD-71`: `RealS3IntegrationTest` skipped locally (requires isolated S3/MinIO); production/staging IAM cross-prefix deny, bucket public-access block, retention, and DPO proof pending. |
| **Owner / Specialist Release Gates** | **NO-GO (Owner Only)** | `USYD-809` (legal/minors/privacy), `USYD-810` (academic/Quran license), `USYD-811` (LiveKit DPA/PoC), `USYD-812` (pricing/refunds/merchant), `USYD-813` (support/safeguarding), `USYD-65` (40 authentic content slots). |
| **Live Checkout / Minors / Recording** | **Explicitly Disabled** | `POST /api/v1/me/checkout-quotes` returns `checkout_enabled: false`. No real charging, minors activation, or LiveKit recording permitted. |
| **Flutter Mobile (`usayd-flutter`)** | **Out of Scope (Read-Only)** | `main` @ `ffb133b`; untouched (`50` unresolved `flutter` issues owned by mobile owner). |

---

## 3. The 5 Unresolved `Highest`-Priority Issues

| Key | Status | Engineering State | Remaining Gate |
|---|---|---|---|
| `USYD-71` | `In Review` | ClamAV 1.5.5 verified locally; signed-URL privacy tests PASS | External AWS IAM cross-prefix deny, S3 public-access block, retention, DPO evidence |
| `USYD-77` | `In Review` | `22/22` reversible MySQL migrations verified; deploy scripts merged | Real staging SHA proof, isolated DB/S3 restore & rollback drill, Cloudflare `urllib` 403 diagnosis |
| `USYD-78` | `In Review` | All 8 `ops/*.md` docs + cross-VM lock verified | Cross-team sign-off & named approvers |
| `USYD-80` | `In Review` | OpenAPI `0.5.0` (`27` paths, `31` ops) lint-verified on `main` | Signed durable release artifact & consumer parity pin update in `usayd-web` |
| `USYD-814` | `In Progress` | Web PR `#38` merged (`4879863`), SSR closed-preview `noindex` verified | Live staging first-party hostname/proxy ingress & host-only cookie verification |

---

## 4. Go/No-Go Summary Recommendation
- **Engineering RC readiness (code, local MySQL/Redis/ClamAV, integrated HTTP E2E, Web build/CI):** **READY (`GO` for internal/staging deployment candidate).**
- **Public production launch:** **`NO-GO`** until `USYD-809..813`, `USYD-65`, `USYD-71`, `USYD-77`, `USYD-814`, and explicit written owner authorization are attached to Jira.

---

## MVP Recovery & Release Checkpoint (2026-12-27T16:00Z)

- **API (`mykholy/usayd-api`):** `main` & live staging @ `f65338e4e12fabffc17c94c0f875136d04e7a5f7` (OpenAPI **`0.10.0`**, `59` verified operations, MySQL + Redis connected). PRs merged this session: `#88`, `#80`, `#81`, `#79`, `#89`, `#90`, `#91`, `#92`, `#93`, `#94`, `#95`.
- **Web (`mykholy/usayd-web`):** `main` & live staging @ `2ae0d7ba7777b09f349a4540cfcf4d53ff9339b9` (`verify-staging.mjs --expected-sha` **8/8 PASS**). PRs merged this session: `#41`, `#42`, `#43`.
- **Delivery (`mykholy/usayd-delivery`):** PR `#36` merged (`90bfd7f`); this checkpoint updates all operational docs.
- **Flutter (`mykholy/usayd-flutter`):** Read-only, untouched.
- **Jira (`USYD`):** **815 total | 132 Done | 644 To Do | 27 In Progress | 12 In Review** (`683` unresolved = `33` Epics + `650` non-Epics; `24` `launch-dec2026-critical` unresolved; `5` Highest unresolved).
- **Real E2E Acceptance:** **15/15 PASS** (including LiveKit HS256 JWT `roomRecord: false`, HMAC webhook dedup, cancel/reschedule, attendance, report draft->publish, renew/refund/cancel, admin RBAC + `require.reason`, reminders).
- **Local MySQL Backup/Restore Rehearsal:** **PASS** (`28/28` tables, `2/2` triggers, `4/4` users; local-only — staging drill remains operator action).
- **Production Verdict:** **NO-GO** (engineering MVP code & E2E complete; blocked on owner gates `USYD-809..813`, `USYD-65`, VIDEO contract `USYD-93`, and staging operator actions).

---

## Final Release Candidate Checkpoint (2026-12-27T16:28Z)

- **API (`mykholy/usayd-api`):** `main` & live staging @ `a863e26350b9cebe1d0ce8b0319ef90600c9208f` (OpenAPI **`0.11.0`**, `61` verified ops, SHA256 `2bf0b1257b15ec9cf3c71051628967ae8e39c422174dbc2e204ec6a023592926`). Merged PRs `#96` (`b9d7d03`, Laravel scheduler) and `#97` (`a863e26`, `USYD-348` & `USYD-482` contract aliases). Staging `/up` `200`, `/api/v1/health` `200` (MySQL + Redis connected), `26/26` migrations Ran, pilot catalog seeded (`EG`, 3 programs, 3 EGP plans), `usayd:verify-staging-storage` listing PASS (object-level roundtrip pending).
- **Web (`mykholy/usayd-web`):** `main` & live staging @ `a83bb5d4fe7d758adda92b07d85c77c6b2e92bf3` (`verify-staging.mjs` **8/8 PASS** @ `2026-12-27T16:34:15Z`; `robots.txt` `Disallow: /`). PR `#44` (`67a2559`, first-party `/sanctum/csrf-cookie` `204` + `/api/v1/[...path]` `200` proxy verified live) and PR `#45` (`a83bb5d`, `LiveCatalogStrip` on `/programs`, `100/100` unit + `12/12` Playwright/axe) both **MERGED & DEPLOYED**.
- **Flutter (`mykholy/usayd-flutter`):** `main` @ `ffb133b` — **strictly read-only, untouched**.
- **Jira (`USYD` live):** **`815` total | `134` Done | `644` To Do | `25` In Progress | `12` In Review** (`681` unresolved = `33` Epics + `648` non-Epics; `5` Highest unresolved: `USYD-71`, `77`, `78`, `80`, `814`; `24` `launch-dec2026-critical` unresolved: `5` In Review, `13` In Progress, `6` To Do). Closed since previous checkpoint: `USYD-348`, `USYD-482`.
- **Owner Decision Register & Security:** Consolidated in `ops/OWNER_DECISION_REGISTER_CONSOLIDATED.md` — **urgent rotation required** for previously shared AWS IAM keys and LiveKit API key/secret.
- **Four-Tier Verdicts:** Engineering **GO** · Staging **CONDITIONAL GO** (cron/queue/cookie cutover pending) · Closed Adult-Only Pilot **CONDITIONAL GO** (rotation + LiveKit PoC + S3 roundtrip + staging browser E2E pending) · Public Production **NO-GO** (`USYD-809..813`, `USYD-65`, `USYD-93`).

---

## Dec 28 Parallel Delivery Sprint Checkpoint (`2026-12-28T00:56Z`)

- **Web (`mykholy/usayd-web`):** `main` & live staging @ `75485d6590ff49764493ed6e3a58e0c0b1120b9e` (`verify-staging.mjs` **8/8 PASS** @ `2026-12-28T01:01:14Z`). Merged & deployed PR `#46` (`0b37f0e`: explicit notification/pricing/availability error states, real IANA timezone propagation via `getPreferences()`, bulk `markAllNotificationsRead()`, `datetime-local` teacher scheduling; `101/101` unit + `16/16` Playwright/axe PASS) and PR `#47` (`75485d6`: `implemented-v0.11.0.manifest.json`, `61` ops; `102/102` unit PASS).
- **Live Staging Proof (NO mocks):**
  - Host-only cookies verified (`XSRF-TOKEN` & `usayd_staging_session` without `Domain`, `Secure`, `SameSite=Lax`, session `HttpOnly`, `Cache-Control: no-store`).
  - Real Chromium auth E2E **PASS**: `register 201`, `me 200` (`Africa/Cairo`), reload `200`, cross-role admin `403/403`, CSRF-rotated relogin `200` → `logout 200` → `me 401`, invalid credentials `401`, **0 5xx**.
  - S3 `--object-roundtrip` **PASS** (owner run on `shobeklobek`); Redis `7.4.2` active & Supervisor `worker-1278621` RUNNING (`0` failed jobs); outbox `847.19 ms` (`2026-12-27T18:58:02Z`).
  - Live visual QA screenshots inspected (`home_ar_1440`, `programs_ar_1440`, `programs_ar_390`, `learner_en_1440`).
- **Jira (`USYD` live):** **`815` total | `134` Done | `644` To Do | `24` In Progress | `13` In Review** (`USYD-814` moved `In Progress → In Review`; `24` `launch-dec2026-critical` unresolved = `6` In Review, `12` In Progress, `6` To Do; `28` release-related unresolved incl. `USYD-78`, `93`, `361`, `367`).
- **Deadline Execution Matrix:** [DEC30_RELEASE_EXECUTION_MATRIX.md](DEC30_RELEASE_EXECUTION_MATRIX.md) (`3`-scenario forecast: Conservative `137` Done / Expected `141` Done / Accelerated `149` Done).

---

## Dec 30 Accelerated Delivery Sprint Checkpoint (`2026-12-28T02:26Z`)

- **API (`mykholy/usayd-api`):** `main` & live staging @ `77fa12ea19ab66176bae6bf72bcf5719d045289b` (PR `#98`: `GET /api/v1/admin/audit-events`, OpenAPI **`0.12.0`**, `62` ops, SHA256 `e3fc87dd17496b263991dd592b2597b57b6396eb71afa663d28641badb537af7`; PR `#99`: fixed live-staging unauthenticated **HTTP `500` → `401`** `problem+json` when `Accept: application/json` is omitted — verified live on `/api/v1/me`, `/api/v1/admin/users`, `/api/v1/admin/audit-events`, and Web proxy).
- **Web (`mykholy/usayd-web`):** `main` & live staging @ `12eece9b8f9ba15ce7494e3e97112f3495be63e4` (PR `#48`: admin `audit-events` tab, `LearnerLessonDetail` IANA timezone, `LiveProgramDetailPanel` on `/programs/[slug]`, OpenAPI `0.12.0` pin manifest; `20/20` Playwright/axe PASS; `verify-staging.mjs` **`8/8` PASS** @ `2026-12-28T02:26:08Z`; live Chromium `/programs/quran-memorization` renders **`1200.00 EGP / monthly`**).
- **Flutter (`mykholy/usayd-flutter`):** `ffb133be55cb3f1c5fcc19f8df6c780be9065bc4` — **read-only, untouched**.
- **Jira (`USYD` live):** **`815` total | `134` Done | `644` To Do | `23` In Progress | `14` In Review** (`USYD-119` moved `In Progress → In Review`; `24` `launch-dec2026-critical` unresolved = `7` In Review, `11` In Progress, `6` To Do; `28` release-related unresolved).


## Dec 28 Jira Reconciliation & Staging Verification Checkpoint (`2026-12-28T07:52Z`)

- **Live Jira (`USYD`):** **`815` total | `138` Done | `643` To Do | `23` In Progress | `11` In Review** (`677` unresolved = `33` Epics + `644` non-Epics; `24` `launch-dec2026-critical` unresolved = `7` In Review, `11` In Progress, `6` To Do).
- **Staging Verification:** Web staging 8/8 routes PASS (`12eece9b`), API staging healthy (`77fa12ea`), host-only cookies and Chromium auth E2E verified on Web `a83bb5d` / API `a863e26` (`2026-12-28T00:43–00:46Z`), with Web `12eece9b` `verify-staging.mjs 8/8` + program page Chromium render (`02:26:08Z`) while `/login` UI stays closed notice per `USYD-528`.
- **3-Scenario Dec 30 Forecast:** Conservative `141` Done / Expected `144` Done / Accelerated `154` Done (`ops/DEC30_RELEASE_EXECUTION_MATRIX.md`).


## Final Swarm Delivery Checkpoint (`2026-12-28T16:00Z`)

- **API (`mykholy/usayd-api`):** `main` & live staging @ `2ee3a1a98444e0e70bb9575ecbc7d2844251bb73` (OpenAPI **`0.15.0`**, `69` ops, SHA256 `fb8c4988a61a3284b29719b4ef9e1690c41e1b9a465ea256c0cc9b97eeb1876d`, blob `45a7ff00e618b511f48de671641605fe8700a04e`; all Swarm PRs #100–#112 merged: IAM hardening, booking/teacher availability constraints, payments checkout & webhook HMAC replay protection, classroom LiveKit sessions & evaluation reports/progress).
- **Web (`mykholy/usayd-web`):** `main` & live staging @ `92d006487bedc02aab502285ba60a20b565d6615` (PRs #50, #52 `/classroom/[lessonId]`, #51 fail-closed staging `/login` gate, #49 visual QA & zero overflow, #53 E2E test hardening, #54 SEO & privacy-safe analytics, #55 OpenAPI `0.15.0` manifest pin). Live staging verification **8/8 PASS** (`verify-staging.mjs`), `/classroom/test-id` HTTP 200, `/login?staging=1` fail-closed.
- **Flutter (`mykholy/usayd-flutter`):** `ffb133be55cb3f1c5fcc19f8df6c780be9065bc4` — **read-only, untouched**.
- **Delivery (`mykholy/usayd-delivery`):** PR #41 merged (`574c2f66`).
- **Jira (`USYD` live):** **`815` total | `138` Done | `643` To Do | `23` In Progress | `11` In Review** (`677` unresolved = `33` Epics + `644` non-Epics; `24` `launch-dec2026-critical` unresolved = `7` In Review, `11` In Progress, `6` To Do).




