# Usayd Academy — Execution Queue

**Snapshot date:** `2026-12-27`  
**Source of truth:** Live Jira Cloud (`815` total, `717` unresolved) + live GitHub open PRs (`16` API, `4` Web).  
**Allowed classifications (8 exact categories):** `Verified implemented`, `Partially implemented`, `P0 release blocker`, `P1 MVP enhancement`, `Post-MVP`, `Duplicate`, `Blocked`, `Epic or tracking container`.

---

## 1. Highest Priority Unresolved (5 Issues)

| Key | Status | Classification | Rationale / Current State |
|---|---|---|---|
| `USYD-814` | `In Progress` | `P0 release blocker` | First-party staging Web/API ingress & host-only session boundary. Web PR `#38` (draft, green CI) prepared; live staging ingress/Cloudflare cutover remains required. |
| `USYD-71` | `In Review` | `Blocked` | Storage privacy & signed links. Code/synthetic S3 roundtrip done; waiting on external IAM/retention/scanner/DPO evidence. |
| `USYD-77` | `In Review` | `Blocked` | Staging deploy & reversible migration protocol. Scripts merged (`#49/#50`); waiting on real staging revision proof, restore/rollback drill, and Cloudflare `urllib` 403 root cause. |
| `USYD-80` | `In Review` | `Partially implemented` | Cross-repo compatibility & published contracts. `v0.3.0` (`19` ops) pinned and byte-verified; signed durable release artifact & consumer parity remain open. |
| `USYD-78` | `In Review` | `Partially implemented` | Documentation, operational bootstrap & ADRs. Core docs & `ops/` bootstrap complete; cross-team sign-off & named approvers pending. |

---

## 2. All 30 `launch-dec2026-critical` Issues

| # | Key | Status | Priority | Classification | Summary & Next Action |
|---:|---|---|---|---|---|
| 1 | `USYD-64` | `In Review` | High | `Epic or tracking container` | Release coordination across API–Web–Flutter (tracks staging & owner evidence) |
| 2 | `USYD-65` | `In Progress` | High | `Blocked` | Approve owner content slots & authentic media (40 slots / 11 screens inventoried; owner-supplied media required) |
| 3 | `USYD-71` | `In Review` | Highest | `Blocked` | Storage privacy & signed links (external IAM/DPO/retention evidence) |
| 4 | `USYD-77` | `In Review` | Highest | `Blocked` | Staging deploy & reversible migration protocol (staging/rollback evidence) |
| 5 | `USYD-80` | `In Review` | Highest | `Partially implemented` | Cross-repo compatibility & published contracts (`v0.3.0` verified; signed release open) |
| 6 | `USYD-84` | `In Progress` | High | `P0 release blocker` | IAM contract approval & reconciliation (API PR `#74` draft, green CI; depends on `USYD-80`) |
| 7 | `USYD-87` | `In Progress` | High | `P0 release blocker` | GEO market/pricing contract candidate (API PR `#52` ready, green CI; awaits approval) |
| 8 | `USYD-88` | `To Do` | High | `P1 MVP enhancement` | PROF contract approval (scope, OpenAPI, state machine) |
| 9 | `USYD-89` | `In Progress` | High | `P0 release blocker` | CURR public catalogue contract candidate (API PR `#55` ready, green CI; depends on `USYD-80`) |
| 10 | `USYD-90` | `In Progress` | High | `P1 MVP enhancement` | TCHR publication policy candidate (API PR `#77` draft, green CI) |
| 11 | `USYD-92` | `In Progress` | High | `P0 release blocker` | BOOK contract approval (unblocks live booking wiring for `USYD-357/358/415`) |
| 12 | `USYD-99` | `In Progress` | High | `P0 release blocker` | PAY subscription lifecycle candidate (API PR `#58` ready, green CI) |
| 13 | `USYD-112` | `In Review` | High | `P0 release blocker` | Web browser cookie session & CSRF transport (Web PR `#11` ready, green CI; awaits security approval) |
| 14 | `USYD-119` | `In Progress` | High | `Partially implemented` | Web release pipeline & staging preview (public smoke passed; immutable staging revision open) |
| 15 | `USYD-337` | `In Progress` | High | `Partially implemented` | `POST /api/v1/auth/login` (implemented in `routes/api.php`; staging cookie/CSRF proof pending `USYD-814`) |
| 16 | `USYD-338` | `In Progress` | High | `Partially implemented` | `POST /api/v1/auth/refresh` (implemented in `routes/api.php`; staging rotation proof pending `USYD-814`) |
| 17 | `USYD-344` | `To Do` | High | `P0 release blocker` | `GET /api/v1/programs` (Wave 2 API endpoint; blocked on `USYD-89` approval) |
| 18 | `USYD-345` | `To Do` | High | `P0 release blocker` | `GET /api/v1/programs/{programId}` (Wave 2 API endpoint; blocked on `USYD-89` approval) |
| 19 | `USYD-406` | `To Do` | High | `P0 release blocker` | `GET /api/v1/public/markets` (Wave 2 API endpoint; blocked on `USYD-87` approval) |
| 20 | `USYD-407` | `To Do` | High | `P0 release blocker` | `GET /api/v1/public/pricing` (Wave 2 API endpoint; blocked on `USYD-87` approval) |
| 21 | `USYD-514` | `In Progress` | High | `Partially implemented` | UX-PUBLIC-001 Marketing Home (prelaunch UI merged; live catalogue & `USYD-65` content open) |
| 22 | `USYD-515` | `In Progress` | High | `Partially implemented` | UX-PUBLIC-002 Programs Directory (UI merged; awaits live `GET /programs`) |
| 23 | `USYD-516` | `In Progress` | High | `Partially implemented` | UX-PUBLIC-003 Program Detail (UI merged; awaits live `GET /programs/{programId}`) |
| 24 | `USYD-528` | `In Progress` | High | `P0 release blocker` | UX-AUTH-003 Login screen (Web PR `#35` draft stacked on `#11`; retarget to `main` after `#11`) |
| 25 | `USYD-809` | `To Do` | High | `Blocked` | Pre-launch gate: legal identity, eligible markets, minors, privacy consent (Owner/Legal) |
| 26 | `USYD-810` | `To Do` | High | `Blocked` | Pre-launch gate: Quran license, competition terms, age modes, tagline, badges (Owner/Academic) |
| 27 | `USYD-811` | `To Do` | High | `Blocked` | Pre-launch gate: LiveKit vendor & region/DPA/PoC acceptance (Owner/Vendor) |
| 28 | `USYD-812` | `To Do` | High | `Blocked` | Pre-launch gate: commercial price books, renewal/refunds, payroll terms (Owner/Finance) |
| 29 | `USYD-813` | `To Do` | High | `Blocked` | Pre-launch gate: support staffing & break-glass safeguarding policy (Owner/Ops) |
| 30 | `USYD-814` | `In Progress` | Highest | `P0 release blocker` | First-party staging Web/API ingress & host-only session boundary (Web PR `#38`) |

---

## 3. Remaining Active Issues (`In Progress` / `In Review`, excluding those above)

All 56 active issues are accounted for: 20 are in the 30 `launch-dec2026-critical` table above + `USYD-78` in Section 1 = 21; the remaining **35** are listed below.

### Non-Flutter Active (23 Issues)

| Key | Status | Classification | Summary / Linked Candidate |
|---|---|---|---|
| `USYD-86` | `In Progress` | `Partially implemented` | I18N scope/OpenAPI/state-machine (locale/timezone PATCH live; full contract sign-off open) |
| `USYD-95` | `In Progress` | `P1 MVP enhancement` | ATT scope/OpenAPI/state-machine approval |
| `USYD-109` | `In Progress` | `Partially implemented` | Web design tokens & component primitives (fonts/visual coverage pending) |
| `USYD-110` | `In Progress` | `Partially implemented` | Web AR/EN RTL, themes & locale switch (authenticated preference sync pending) |
| `USYD-111` | `In Progress` | `Partially implemented` | Web App Router public & role layouts (public shells merged; role routes gated) |
| `USYD-113` | `In Progress` | `Partially implemented` | Web form & validation framework (RFC 7807 mapper merged; product form wiring open) |
| `USYD-115` | `In Progress` | `Partially implemented` | Web search & public SEO infrastructure (prelaunch SEO merged; live catalogue open) |
| `USYD-357` | `In Progress` | `Partially implemented` | `GET /api/v1/bookings` — API PR `#63` (draft, green CI; app query only) |
| `USYD-358` | `In Progress` | `Partially implemented` | `POST /api/v1/bookings` — API PR `#65` (draft, green CI; app port only) |
| `USYD-361` | `In Progress` | `P1 MVP enhancement` | `POST /api/v1/lessons/{lessonId}/join` (join timing domain merged `#60`; HTTP route open) |
| `USYD-362` | `In Progress` | `Partially implemented` | `POST /api/v1/lessons/{lessonId}/report` — API PR `#66` (draft, green CI) |
| `USYD-363` | `In Progress` | `Partially implemented` | `GET /api/v1/lessons/{lessonId}/report` — API PR `#64` (draft, green CI) |
| `USYD-366` | `In Progress` | `Partially implemented` | `GET /api/v1/subscriptions` — API PR `#62` (draft, green CI) |
| `USYD-411` | `In Progress` | `Partially implemented` | `POST /api/v1/me/checkout-quotes` (arithmetic merged `#61`; HTTP route open) |
| `USYD-415` | `In Progress` | `Partially implemented` | `GET /api/v1/booking/available-slots` — API PR `#70` (draft, green CI) |
| `USYD-537` | `In Progress` | `Partially implemented` | UX-LEARNER-007 Calendar (UI agenda merged `#33`; awaits live API) |
| `USYD-538` | `In Progress` | `Partially implemented` | UX-LEARNER-008 Booking Wizard (bilingual selection merged `#37`; awaits live API) |
| `USYD-539` | `In Progress` | `Partially implemented` | UX-LEARNER-009 Lesson Detail (presentation merged `#30`; awaits live API) |
| `USYD-541` | `In Progress` | `Partially implemented` | UX-LEARNER-011 Post-Lesson Report (presentation merged `#32`; awaits live API) |
| `USYD-564` | `In Progress` | `P1 MVP enhancement` | UX-LEARNER-029 Subscription & Billing (awaiting API contract & `USYD-812`) |
| `USYD-574` | `In Progress` | `Partially implemented` | UX-TEACHER-007 Lesson Report Editor (fields/boundary merged `#31`; awaits live API) |
| `USYD-632` | `In Progress` | `Partially implemented` | UX-GLOB-006 Regional Checkout Quote — Web PR `#34` (ready, CI green) |
| `USYD-743` | `In Progress` | `Partially implemented` | API contract mock server + generated SDK parity (partial intake merged `#40`) |

### Flutter Read-Only Active (12 Issues — Mobile Owner Scope, Do Not Modify)

| Key | Status | Classification | Summary |
|---|---|---|---|
| `USYD-756` | `In Progress` | `Post-MVP` | Mobile premium chat design & UI on sample data |
| `USYD-768` | `In Progress` | `Post-MVP` | Chat 4/4: rich messages (sample data) |
| `USYD-772` | `In Progress` | `Post-MVP` | Mobile subscription journey container (sample data) |
| `USYD-773` | `In Review` | `Post-MVP` | Subscribe 1/12: plan details & `checkout_v1` flag |
| `USYD-778` | `In Review` | `Post-MVP` | Subscribe 6/12: activation |
| `USYD-779` | `In Review` | `Post-MVP` | Subscribe 7/12: my subscription & billing |
| `USYD-780` | `In Review` | `Post-MVP` | Subscribe 8/12: renewal |
| `USYD-781` | `In Review` | `Post-MVP` | Subscribe 9/12: change a lesson |
| `USYD-782` | `In Review` | `Post-MVP` | Subscribe 10/12: refund requests |
| `USYD-783` | `In Progress` | `Post-MVP` | Subscribe 11/12: minors (guardian approval) |
| `USYD-787` | `In Progress` | `Post-MVP` | Mobile Paper visual identity |
| `USYD-801` | `In Progress` | `Post-MVP` | Fiqh 5/5: consultations & teacher notification view |

---

## 4. Open PR Recovery Queue (Verified 2026-12-27)

### `mykholy/usayd-api` (`16` open)

| PR | Draft | Mergeable | Classification | Action |
|---:|---|---|---|---|
| `#82` | No | `MERGEABLE` | `P0 release blocker` | Outbox worker test queue isolation (`fix/outbox-worker-test-queue-isolation`). Wait for `api-quality` & fix `dependency-security` failure. |
| `#73` | No | `MERGEABLE` | `P0 release blocker` | Reject non-replayable cookie responses atomically (`USYD-T0025`). All checks green; ready for review/merge. |
| `#74` | Yes | `MERGEABLE` | `P0 release blocker` | IAM contract reconciliation (`USYD-T0038` / `USYD-84`). Green CI; review/un-draft. |
| `#52` | No | `MERGEABLE` | `P0 release blocker` | GEO market/pricing contract candidate (`USYD-87`). Green CI; awaits owner/tech approval. |
| `#55` | No | `MERGEABLE` | `P0 release blocker` | CURR public catalogue contract candidate (`USYD-89`). Green CI; awaits `USYD-80`/tech approval. |
| `#58` | No | `MERGEABLE` | `P0 release blocker` | PAY subscription lifecycle candidate (`USYD-99`). Green CI; awaits approval. |
| `#77` | Yes | `MERGEABLE` | `P1 MVP enhancement` | TCHR publication policy candidate (`USYD-T0044` / `USYD-90`). Green CI. |
| `#62` | Yes | `MERGEABLE` | `P1 MVP enhancement` | Own-subscription query (`USYD-366`). Green CI; wire in Wave 2. |
| `#63` | Yes | `MERGEABLE` | `P1 MVP enhancement` | Own-booking schedule query (`USYD-357`). Green CI; wire in Wave 2. |
| `#64` | Yes | `MERGEABLE` | `P1 MVP enhancement` | Published lesson report query (`USYD-363`). Green CI; wire in Wave 2. |
| `#65` | Yes | `MERGEABLE` | `P1 MVP enhancement` | Transactional booking reservation port (`USYD-358`). Green CI; wire in Wave 2. |
| `#66` | Yes | `MERGEABLE` | `P1 MVP enhancement` | Scoped teacher report draft action (`USYD-362`). Green CI; wire in Wave 2. |
| `#70` | Yes | `MERGEABLE` | `P1 MVP enhancement` | Bounded learner availability query (`USYD-415`). Green CI; wire in Wave 2. |
| `#79` | No | `MERGEABLE` | `P1 MVP enhancement` | Dependabot: `laravel/framework` 13.46.0 → 13.48.0 (green CI). |
| `#80` | No | `MERGEABLE` | `P1 MVP enhancement` | Dependabot: `nunomaduro/collision` 8.9.6 → 8.10.0 (green CI). |
| `#81` | No | `MERGEABLE` | `P1 MVP enhancement` | Dependabot: `phpunit/phpunit` 13.5.2 → 13.5.4 (green CI). |

### `mykholy/usayd-web` (`4` open)

| PR | Draft | Base | Classification | Action |
|---:|---|---|---|---|
| `#38` | Yes | `main` | `P0 release blocker` | `USYD-814`: fail-closed staging session ingress candidate (all 4 checks green). |
| `#11` | No | `main` | `P0 release blocker` | `USYD-112`: browser cookie session & CSRF transport (all 4 checks green; awaits security review). |
| `#35` | Yes | `feat/USYD-T0067-...` | `P0 release blocker` | `USYD-528`: interactive browser login verification (stacked on `#11`; `human-approval-gate` fails due to non-`main` base; retarget after `#11`). |
| `#34` | No | `main` | `P1 MVP enhancement` | `USYD-632`: localized server quote review panel (4 checks green; CodeRabbit in progress). |

---

## 5. Summary of Remaining Non-Active Classifications
- **`Verified implemented`:** `98` Jira `Done` issues (e.g., `13/18` Highest tasks `USYD-54..59`, `66..70`, `76`, `79`, plus `USYD-114`, `USYD-117`, `USYD-815`).
- **`Epic or tracking container`:** `33` Epics (`USYD-1..33`, unresolved `To Do`) + `USYD-64`.
- **`Post-MVP`:** Remaining non-critical roadmap items across S04–S90 (`competitions`, `payroll`, `AI flags`, `educational chat` `USYD-757/769/785/786`, `Fiqh` `USYD-795..808`, `Flutter` sample-data screens).
- **`Duplicate`:** None confirmed open in live audit; `USYD-756..784` reconciled against Dec 5 overlay without re-importing.
