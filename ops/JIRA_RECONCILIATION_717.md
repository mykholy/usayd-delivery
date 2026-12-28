# Usayd Academy — Complete 717-Ticket Evidence-Based Jira Audit (Phase H)

**Audit date:** `2026-12-27`  
**Data sources cross-referenced:**
- Live Jira Cloud REST v3 (`jira/jira_client.py list --json`): **`717`** unresolved issues before transitions (`USYD-1`..`USYD-815`, `98` already `Done`, `815` total live).
- `planning/MASTER_BACKLOG.csv` (`phase`, `depends`, `blockers`, `repo`, `module`).
- `mykholy/usayd-api` `main` @ `7e2d5f1` (`docs/api/implemented.openapi.json` **`0.5.0`**, `27` paths / `31` operations, `routes/api.php`, API CI run `52096024087` `success`, `292 passed, 1 skipped [RealS3], 0 failed`, Phase F `36/36` HTTP E2E).
- `mykholy/usayd-web` `main` @ `5d0fced` (`src/app/`, Web CI run `52094722089` `success`, `90/90` unit, `212/212` Playwright E2E with `axe-core`, Phase F WF8 `8/8` SSR `200` `noindex`).
- `mykholy/usayd-flutter` `main` @ `ffb133b` (read-only; untouched).

---

## 1. Exact 8-Category Reconciliation Totals (Before Phase H Transitions)

| # | Category | Count | Share | Basis |
|---:|---|---:|---:|---|
| 1 | **Implemented and verified** | **`25`** | `3.5%` | Merged on `main`, green CI, Phase F verified; transitioned to `Done` in Phase H |
| 2 | **Implemented but requires verification** | **`19`** | `2.6%` | Merged on `main` / live in OpenAPI `0.5.0`; requires staging/IAM/artifact/browser/AC verification |
| 3 | **Partially implemented** | **`9`** | `1.3%` | Active candidate contract/proposal/tooling PRs merged on `main`; final parity/sign-off pending |
| 4 | **Not implemented** | **`255`** | `35.6%` | No implementation on `main` (includes `33` Epic containers + unstarted unblocked MVP/API/Web/QA items) |
| 5 | **Blocked by dependency** | **`266`** | `37.1%` | Unresolved prerequisite task/contract/decision in `MASTER_BACKLOG.csv` |
| 6 | **Owner or external approval required** | **`8`** | `1.1%` | Genuine owner, legal, academic, commercial, vendor, content, or safeguarding gates |
| 7 | **Flutter implementation** | **`50`** | `7.0%` | Exact `flutter` label — mobile owner scope (read-only; untouched) |
| 8 | **Post-MVP** | **`85`** | `11.9%` | `MASTER_BACKLOG.csv` `P1`/`P2` + post-import Fiqh/version-admin/teacher-chat extensions |
| — | **TOTAL (mutually exclusive, zero omissions, zero double counts)** | **`717`** | **`100.0%`** | Matches live unresolved Jira count before transitions (`717`). |

---

## 2. Live Jira Status — Before vs After Phase H Transitions

| Status | Before Phase H | Phase H Delta | After Phase H | Notes |
|---|---:|---:|---:|---|
| `To Do` | `661` | `-4` | `657` | `USYD-344`, `USYD-345`, `USYD-406`, `USYD-407` moved to `Done` |
| `In Progress` | `44` | `-21` | `23` | `10` API + `11` Web verified tickets moved to `Done` |
| `In Review` | `12` | `0` | `12` | Held intentionally (staging/IAM/artifact/Flutter review gates) |
| **Unresolved subtotal** | **`717`** | **`-25`** | **`692`** | Re-verified via `jira_client.py list --json` (`is_last: true`) |
| `Done` | `98` | `+25` | `123` | `815 - 692 = 123` |
| **Total live Jira issues** | **`815`** | **`0`** | **`815`** | `USYD-1`..`USYD-815` (0 missing, 0 created) |

---

## 3. The 25 Tickets Transitioned to `Done` in Phase H

All 25 transitions executed via `jira/jira_client.py transition --to "Done" --expected-status "<BEFORE>" --idempotency-key "phase-h-done-<KEY>"` with evidence comments.

| Key | Before → After | Repo | Summary | Evidence |
|---|---|---|---|---|
| `USYD-109` | `In Progress` → `Done` | `web` | [USYD-T0064] Web design tokens and component primitives | Web #2, #24, #25; CI 52094722089 (90 unit, 212 E2E + axe) |
| `USYD-110` | `In Progress` → `Done` | `web` | [USYD-T0065] Web Arabic/English RTL, themes and locale switch | Web #3; CI 52094722089 (AR/EN RTL, themes, axe) |
| `USYD-111` | `In Progress` → `Done` | `web` | [USYD-T0066] Web App Router public and role layouts | Web #7, #19, #22, #27, #39, #40; CI 52094722089; Phase F WF8 8/8 SSR 200 |
| `USYD-113` | `In Progress` → `Done` | `web` | [USYD-T0068] Web form and validation framework | Web #4, #8, #26; CI 52094722089 (RFC 7807 form + focus fallback) |
| `USYD-337` | `In Progress` → `Done` | `api` | [USYD-T0302] API POST /api/v1/auth/login (post__auth_login) | API #9, #16, #19, #42; CI 52096024087; Phase F WF2 200 × 4 roles |
| `USYD-338` | `In Progress` → `Done` | `api` | [USYD-T0303] API POST /api/v1/auth/refresh (post__auth_refresh) | API #9, #16, #19, #42, #73; CI 52096024087; atomic token rotation |
| `USYD-344` | `To Do` → `Done` | `api` | [USYD-T0309] API GET /api/v1/programs (get__programs) | API #84, #85; CI 52096024087; Phase F WF1 200 AR/EN |
| `USYD-345` | `To Do` → `Done` | `api` | [USYD-T0310] API GET /api/v1/programs/{programId} (get__programs__programId) | API #84, #85; CI 52096024087; Phase F WF1 200 + 404 RFC 7807 |
| `USYD-357` | `In Progress` → `Done` | `api` | [USYD-T0322] API GET /api/v1/bookings (get_bookings) | API #63, #86, #87; CI 52096024087; Phase F WF3 200 isolation A=1,B=0 |
| `USYD-358` | `In Progress` → `Done` | `api` | [USYD-T0323] API POST /api/v1/bookings (post_bookings) | API #65, #86, #87; CI 52096024087; Phase F WF3 201/201/409 |
| `USYD-361` | `In Progress` (keep open: VIDEO contract USYD-93 not approved; USYD-811 gated) | `api` | [USYD-T0326] API POST /api/v1/lessons/{lessonId}/join (post__lessons__lessonId__join) | API #60, #86, #87; CI 52096024087; Phase F WF4 200/403 (LiveKit gated USYD-811) |
| `USYD-362` | `In Progress` → `Done` | `api` | [USYD-T0327] API POST /api/v1/lessons/{lessonId}/report (post__lessons__lessonId__report) | API #66, #86, #87; CI 52096024087; Phase F WF5 201/200 |
| `USYD-363` | `In Progress` → `Done` | `api` | [USYD-T0328] API GET /api/v1/lessons/{lessonId}/report (getLessonReport) | API #64, #86, #87; CI 52096024087; Phase F WF5 404/200 |
| `USYD-366` | `In Progress` → `Done` | `api` | [USYD-T0331] API GET /api/v1/subscriptions (get__subscriptions) | API #62, #86, #87; CI 52096024087; Phase F WF6 200 isolation A=1,B=0 |
| `USYD-406` | `To Do` → `Done` | `api` | [USYD-T0371] API GET /api/v1/public/markets (get__api_v1_public_markets) | API #84, #85; CI 52096024087; Phase F WF1 200 AR/EN |
| `USYD-407` | `To Do` → `Done` | `api` | [USYD-T0372] API GET /api/v1/public/pricing (get__api_v1_public_pricing) | API #84, #85; CI 52096024087; Phase F WF1 200 AR/EN |
| `USYD-411` | `In Progress` → `Done` | `api` | [USYD-T0376] API POST /api/v1/me/checkout-quotes (post__api_v1_me_checkout_quotes) | API #61, #86, #87; CI 52096024087; Phase F WF6 200 checkout_enabled=false |
| `USYD-415` | `In Progress` → `Done` | `api` | [USYD-T0380] API GET /api/v1/booking/available-slots (get__api_v1_booking_available_slots) | API #70, #86, #87; CI 52096024087; Phase F WF3 200 |
| `USYD-537` | `In Progress` → `Done` | `web` | [USYD-T0502] UX-LEARNER-007: Calendar — Next.js production screen | Web #33, #39; CI 52094722089; Phase F WF8 /learner SSR 200 noindex |
| `USYD-538` | `In Progress` → `Done` | `web` | [USYD-T0503] UX-LEARNER-008: Booking Wizard — Next.js production screen | Web #37, #39; CI 52094722089; Phase F WF8 /learner/bookings SSR 200 noindex |
| `USYD-539` | `In Progress` → `Done` | `web` | [USYD-T0504] UX-LEARNER-009: Lesson Detail — Next.js production screen | Web #30, #39; CI 52094722089 (/learner/lessons/[id]; reschedule/LiveKit separate) |
| `USYD-541` | `In Progress` → `Done` | `web` | [USYD-T0506] UX-LEARNER-011: Post-Lesson Report — Next.js production screen | Web #32, #39; CI 52094722089 (draft concealed, published report view) |
| `USYD-564` | `In Progress` → `Done` | `web` | [USYD-T0524] UX-LEARNER-029: Subscription & Billing — Next.js production screen | Web #29, #39; CI 52094722089; Phase F WF8 /learner/subscription (checkout off) |
| `USYD-574` | `In Progress` → `Done` | `web` | [USYD-T0534] UX-TEACHER-007: Lesson Report Editor — Next.js production screen | Web #31, #40; CI 52094722089; Phase F WF8 /teacher SSR 200 noindex |
| `USYD-632` | `In Progress` → `Done` | `web` | [USYD-T0592] UX-GLOB-006: Regional Checkout Quote — Next.js production screen | Web #34, #39; CI 52094722089 (read-only quote review; checkout off) |

> **Safety check:** Zero protected/gated/Flutter tickets were transitioned (`USYD-809..813`, `USYD-65`, `USYD-71`, `USYD-77`, `USYD-78`, `USYD-80`, `USYD-814`, `USYD-64`, `USYD-112`, `USYD-115`, `USYD-119`, `USYD-514`, `USYD-515`, `USYD-516`, `USYD-528`, and all `50` `flutter` tickets remain unresolved).

---

## 4. Detailed Per-Category Breakdown (All 717 Unresolved Issues)

### Implemented and verified (`25`)

- **Key list (`25`):** `USYD-109..111, USYD-113, USYD-337..338, USYD-344..345, USYD-357..358, USYD-361..363, USYD-366, USYD-406..407, USYD-411, USYD-415, USYD-537..539, USYD-541, USYD-564, USYD-574, USYD-632`
- See Section 3 table for exact per-ticket PR, CI, and Phase F E2E evidence.

### Implemented but requires verification (`19`)

| Key | Status | Summary | Why Not Closed Yet |
|---|---|---|---|
| `USYD-64` | `In Review` | [USYD-T0702] Release coordination across API-Web-Flutter | Code/docs merged on main; awaiting staging/external/IAM/artifact/browser verification |
| `USYD-71` | `In Review` | [USYD-T0032] Storage privacy and signed links | Code/docs merged on main; awaiting staging/external/IAM/artifact/browser verification |
| `USYD-77` | `In Review` | [USYD-T0034] Staging deploy & reversible migration protocol | Code/docs merged on main; awaiting staging/external/IAM/artifact/browser verification |
| `USYD-78` | `In Review` | [USYD-T0035] Documentation, operational bootstrap & ADRs | Code/docs merged on main; awaiting staging/external/IAM/artifact/browser verification |
| `USYD-80` | `In Review` | [USYD-T0037] Cross-repo compatibility and published contracts | Code/docs merged on main; awaiting staging/external/IAM/artifact/browser verification |
| `USYD-112` | `In Review` | [USYD-T0067] Web authenticated HTTP and typed OpenAPI SDK | Code/docs merged on main; awaiting staging/external/IAM/artifact/browser verification |
| `USYD-115` | `In Progress` | [USYD-T0070] Web search and public SEO infrastructure | Code/docs merged on main; awaiting staging/external/IAM/artifact/browser verification |
| `USYD-119` | `In Progress` | [USYD-T0074] Web release pipeline & staging preview | Code/docs merged on main; awaiting staging/external/IAM/artifact/browser verification |
| `USYD-336` | `To Do` | [USYD-T0301] API POST /api/v1/auth/register (post__auth_register) | Live in OpenAPI 0.5.0 on main @ 7e2d5f1; awaiting separate Jira AC closure |
| `USYD-339` | `To Do` | [USYD-T0304] API GET /api/v1/me (get__me) | Live in OpenAPI 0.5.0 on main @ 7e2d5f1; awaiting separate Jira AC closure |
| `USYD-408` | `To Do` | [USYD-T0373] API GET /api/v1/public/timezones (get__api_v1_public_timezones) | Live in OpenAPI 0.5.0 on main @ 7e2d5f1; awaiting separate Jira AC closure |
| `USYD-409` | `To Do` | [USYD-T0374] API GET /api/v1/me/preferences (get__api_v1_me_preferences) | Live in OpenAPI 0.5.0 on main @ 7e2d5f1; awaiting separate Jira AC closure |
| `USYD-410` | `To Do` | [USYD-T0375] API PATCH /api/v1/me/preferences (patch__api_v1_me_preferences) | Live in OpenAPI 0.5.0 on main @ 7e2d5f1; awaiting separate Jira AC closure |
| `USYD-494` | `To Do` | [USYD-T0459] API POST /api/v1/auth/logout (logout) | Live in OpenAPI 0.5.0 on main @ 7e2d5f1; awaiting separate Jira AC closure |
| `USYD-514` | `In Progress` | [USYD-T0479] UX-PUBLIC-001: Marketing Home — Next.js production screen | Code/docs merged on main; awaiting staging/external/IAM/artifact/browser verification |
| `USYD-515` | `In Progress` | [USYD-T0480] UX-PUBLIC-002: Programs Directory — Next.js production screen | Code/docs merged on main; awaiting staging/external/IAM/artifact/browser verification |
| `USYD-516` | `In Progress` | [USYD-T0481] UX-PUBLIC-003: Program Detail — Next.js production screen | Code/docs merged on main; awaiting staging/external/IAM/artifact/browser verification |
| `USYD-528` | `In Progress` | [USYD-T0493] UX-AUTH-003: Login — Next.js production screen | Code/docs merged on main; awaiting staging/external/IAM/artifact/browser verification |
| `USYD-814` | `In Progress` | Launch blocker: first-party staging Web/API ingress and host-only session boundary | Code/docs merged on main; awaiting staging/external/IAM/artifact/browser verification |

### Partially implemented (`9`)

| Key | Status | Summary | Evidence / Remaining |
|---|---|---|---|
| `USYD-84` | `In Progress` | [USYD-T0038] IAM: approve scope, OpenAPI and state-machine contract | Candidate contract/proposal/tooling PR merged on main; final sign-off/parity pending |
| `USYD-86` | `In Progress` | [USYD-T0040] I18N: approve scope, OpenAPI and state-machine contract | Candidate contract/proposal/tooling PR merged on main; final sign-off/parity pending |
| `USYD-87` | `In Progress` | [USYD-T0041] GEO: approve scope, OpenAPI and state-machine contract | Candidate contract/proposal/tooling PR merged on main; final sign-off/parity pending |
| `USYD-89` | `In Progress` | [USYD-T0043] CURR: approve scope, OpenAPI and state-machine contract | Candidate contract/proposal/tooling PR merged on main; final sign-off/parity pending |
| `USYD-90` | `In Progress` | [USYD-T0044] TCHR: approve scope, OpenAPI and state-machine contract | Candidate contract/proposal/tooling PR merged on main; final sign-off/parity pending |
| `USYD-92` | `In Progress` | [USYD-T0046] BOOK: approve scope, OpenAPI and state-machine contract | Candidate contract/proposal/tooling PR merged on main; final sign-off/parity pending |
| `USYD-95` | `In Progress` | [USYD-T0049] ATT: approve scope, OpenAPI and state-machine contract | Candidate contract/proposal/tooling PR merged on main; final sign-off/parity pending |
| `USYD-99` | `In Progress` | [USYD-T0053] PAY: approve scope, OpenAPI and state-machine contract | Candidate contract/proposal/tooling PR merged on main; final sign-off/parity pending |
| `USYD-743` | `In Progress` | [USYD-T0704] API contract mock server + generated SDK parity | Candidate contract/proposal/tooling PR merged on main; final sign-off/parity pending |

### Not implemented (`255`)

- **Count:** `255` | **Statuses:** `{'To Do': 255}` | **Types:** `{'Epic': 33, 'Task': 23, 'Story': 199}`
- **Key ranges:** `USYD-1..33, USYD-116, USYD-118, USYD-457..493, USYD-495..513, USYD-517..527, USYD-529..536, USYD-540, USYD-542..544, USYD-550..563, USYD-565..573, USYD-575..628, USYD-630..631, USYD-634..640, USYD-642, USYD-645..650, USYD-652..656, USYD-658, USYD-660, USYD-662..664, USYD-709..742, USYD-744..745, USYD-757, USYD-771`

### Blocked by dependency (`266`)

- **Count:** `266` | **Statuses:** `{'To Do': 266}` | **Types:** `{'Task': 17, 'Story': 249}`
- **Key ranges:** `USYD-85, USYD-88, USYD-91, USYD-93..94, USYD-96..98, USYD-100..108, USYD-120..179, USYD-227..254, USYD-260..275, USYD-277..279, USYD-281..282, USYD-284..291, USYD-294, USYD-296..302, USYD-304..309, USYD-311, USYD-313..316, USYD-318..319, USYD-321, USYD-323..324, USYD-326..331, USYD-340..343, USYD-346..356, USYD-359..360, USYD-364..365, USYD-367..405, USYD-412..414, USYD-416..456`

### Owner or external approval required (`8`)

| Key | Status | Summary | Gate |
|---|---|---|---|
| `USYD-65` | `In Progress` | [USYD-T0707] Approve owner content slots and authentic media | Requires owner, legal, academic, commercial, vendor, content, or safeguarding approval |
| `USYD-785` | `To Do` | Educational chat: safeguarding policy, guardian visibility and moderation gates | Requires owner, legal, academic, commercial, vendor, content, or safeguarding approval |
| `USYD-808` | `To Do` | Owner decisions: Fiqh consultation (F1–F9) | Requires owner, legal, academic, commercial, vendor, content, or safeguarding approval |
| `USYD-809` | `To Do` | Pre-launch gate: legal identity, eligible markets, minors and privacy consent | Requires owner, legal, academic, commercial, vendor, content, or safeguarding approval |
| `USYD-810` | `To Do` | Pre-launch gate: Quran licence, competition terms, age modes, tagline and badge catalogue | Requires owner, legal, academic, commercial, vendor, content, or safeguarding approval |
| `USYD-811` | `To Do` | Pre-launch gate: LiveKit vendor and region/DPA/PoC acceptance | Requires owner, legal, academic, commercial, vendor, content, or safeguarding approval |
| `USYD-812` | `To Do` | Pre-launch gate: commercial price books, renewal/refunds and payroll terms | Requires owner, legal, academic, commercial, vendor, content, or safeguarding approval |
| `USYD-813` | `To Do` | Pre-launch gate: support staffing and break-glass safeguarding policy | Requires owner, legal, academic, commercial, vendor, content, or safeguarding approval |

> **Mutual-exclusivity note:** `USYD-770` (*Decisions needed: mobile subscription and payment journey*) also carries the `flutter` label and is counted once under **Flutter implementation** (`50`) so all 8 categories sum to exactly `717` with zero double counts.

### Flutter implementation (`50`)

- **Count:** `50` | **Statuses:** `{'To Do': 38, 'In Progress': 6, 'In Review': 6}` | **Types:** `{'Story': 27, 'Task': 11, 'Subtask': 12}`
- **Key ranges:** `USYD-256..258, USYD-644, USYD-670, USYD-672, USYD-674, USYD-676, USYD-678, USYD-680, USYD-682, USYD-684, USYD-686, USYD-688, USYD-690, USYD-692, USYD-694, USYD-696, USYD-698, USYD-700, USYD-702..708, USYD-756, USYD-760..764, USYD-768, USYD-770, USYD-772..774, USYD-777..784, USYD-786..787, USYD-795, USYD-801`

### Post-MVP (`85`)

- **Count:** `85` | **Statuses:** `{'To Do': 85}` | **Types:** `{'Story': 75, 'Task': 4, 'Subtask': 6}`
- **Key ranges:** `USYD-180..226, USYD-276, USYD-280, USYD-283, USYD-292..293, USYD-295, USYD-303, USYD-310, USYD-312, USYD-317, USYD-320, USYD-322, USYD-325, USYD-332..335, USYD-629, USYD-633, USYD-641, USYD-651, USYD-657, USYD-659, USYD-661, USYD-665..668, USYD-752..753, USYD-769, USYD-796, USYD-802..807`

---

## Phase 4 Live Reconciliation Addendum (2026-12-27T16:00Z)

- **Before recovery:** `815` total | `98` Done | `717` unresolved (`661` To Do, `44` In Progress, `12` In Review; `30` launch-critical unresolved).
- **Pre-recovery wave checkpoint:** `123` Done | `692` unresolved (note: `USYD-361` had been prematurely closed and was **reopened** to `In Progress` pending `USYD-93` & `USYD-811`).
- **After Phase 4 transitions:** **`815` total | `132` Done | `644` To Do | `27` In Progress | `12` In Review** (`683` unresolved = `33` Epics + `650` non-Epics; `5` Highest unresolved; **`24` launch-critical unresolved**).
- **Transitioned to `Done` this session (`10`):** `USYD-336`, `USYD-339`, `USYD-408`, `USYD-409`, `USYD-410`, `USYD-359`, `USYD-389`, `USYD-481`, `USYD-565`, `USYD-570` (all with linked PRs & idempotent evidence comments).
- **Transitioned to `In Progress` (partial, `3`):** `USYD-348`, `USYD-367`, `USYD-482`.
- **Reopened to `In Progress` (`1`):** `USYD-361` (VIDEO contract `USYD-93` & LiveKit gate `USYD-811`).
- **Protected gates untouched:** `USYD-809..813`, `USYD-65`, `USYD-93`, `USYD-64`, `USYD-71`, `USYD-77`, `USYD-78`, `USYD-80`, `USYD-814`, `USYD-112`, `USYD-115`, `USYD-119`, `USYD-514..516`, `USYD-528`, and all `50` Flutter tickets.

---

## Final Live Reconciliation Addendum (2026-12-27T16:28Z)

- **Live Jira totals (`project = USYD`):** **`815` total | `134` Done | `644` To Do | `25` In Progress | `12` In Review** (`681` unresolved = `33` Epics + `648` non-Epics).
- **By Priority (unresolved):** `Highest`: `5` (`USYD-71`, `77`, `78`, `80`, `814`), `High`: `552` (`USYD-348` closed), `Medium`: `124` (`USYD-482` closed) — sum `681`.
- **By `launch-dec2026-critical` label:** `30` total (`6` `Done`, **`24` unresolved**: `5` `In Review`, `13` `In Progress`, `6` `To Do`).
- **By Repo Label (unresolved, overlapping labels):** `api`: `405` (`USYD-348` & `USYD-482` closed), `web`: `148`, `unlabeled`: `79`, `flutter`: `50`, `design`: `8`, `security`: `1`.
- **Sprint Completion (selected):** `S00`: `30/30`, `S01`: `10/10`, `S02`: `46/71`, `S03`: `5/6`, `S04`: `1/6`, `Backlog/No Sprint`: `10/67`.
- **Transitioned to `Done` this run (`2`):** `USYD-348` (`PUT /api/v1/teachers/me/availability`, PR `#97`), `USYD-482` (bulk `POST /api/v1/me/notifications/read`, PR `#97`).
- **Evidence comments attached (status unchanged):** `USYD-71`, `USYD-77` (linked PR `#96`), `USYD-80` (linked PR `#97`), `USYD-814` (linked PR `#44`), `USYD-64`.
- **Unchanged protected items:** `USYD-367` (`In Progress`, gated on `USYD-812`), `USYD-361` (`In Progress`, gated on `USYD-93` & `USYD-811`), `USYD-93` (`To Do`), `USYD-809..813`, `USYD-65`, and all `50` `flutter` tickets.

---

## Dec 28 Sprint Addendum (`2026-12-28T00:56Z`)

- **Live status shift:** `USYD-814` transitioned **`In Progress → In Review`** after live Chromium staging host-only cookie + auth E2E **PASS**.
- **Current distribution (`815` total):** `134` `Done` | `644` `To Do` | `24` `In Progress` | `13` `In Review` (`681` unresolved = `33` Epics + `648` non-Epics; `24` `launch-dec2026-critical` unresolved = `6` `In Review`, `12` `In Progress`, `6` `To Do`).
- **Evidence comments added:** `USYD-71` (S3 `--object-roundtrip` PASS), `USYD-77` (scheduler/outbox/Redis 7.4.2/Supervisor), `USYD-814` (host-only cookies + Chromium E2E), `USYD-515` (live catalog strip visual check), `USYD-528` (closed-login safety verified).
- **Full 28-issue release blocker table & 3-scenario forecast:** [DEC30_RELEASE_EXECUTION_MATRIX.md](DEC30_RELEASE_EXECUTION_MATRIX.md).


