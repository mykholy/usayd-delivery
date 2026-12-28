# Usayd Academy — December 30, 2026 Release Execution Matrix

**Updated:** `2026-12-28T00:48Z` (`2026-12-28 02:48 Africa/Cairo`)  
**Target RC:** `2026-12-29 23:59 Africa/Cairo` (`2026-12-29T21:59Z`)  
**Target Handover / Launch Decision:** `2026-12-30 Africa/Cairo`  
**Live Scope:** All **`28`** known unresolved release-related issues (`24` labeled `launch-dec2026-critical` + `4` additional dependencies: `USYD-78`, `USYD-93`, `USYD-361`, `USYD-367`).

---

## 1. Release Blocker Execution Matrix (`28` Issues)

**Forecast Categories (Mutually Exclusive — zero double-counting):**
- **A:** Verified `Done`
- **B:** Expected `Done` by Dec 30
- **C:** At risk
- **D:** Owner / Vendor / Operator blocked
- **E:** Deferred from December MVP
- **F:** Flutter-owned (`50` separate issues outside this `28`-item table)

| Key | Summary | Repo | Priority | Jira Status | Actual Impl Status | Acceptance Criteria (Concise) | Dependencies | Workstream | Est. Remaining | Earliest Start (Cairo) | Target (Cairo) | PR Link | CI Status | Staging Accept Req | Owner Approval Req | Current Blocker | Confidence | Forecast |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `USYD-64` | Release coordination across API-Web-Flutter | All | High | `In Review` | Engineering complete; ops active | Cross-repo release sign-off, SHA parity, Go/No-Go | `USYD-77`, `80`, `809..813` | F | 2h | Now | Dec 30 18:00 | Delivery #38 | PASS | Yes | Yes | Owner approvals + staging restore | High | **D** |
| `USYD-65` | Approve owner content slots & authentic media | Delivery/Web | High | `In Progress` | Editorial & live strip deployed; media pending | 40 authentic slots across 11 public screens | Owner assets | E/D | Owner | Pending | TBD | — | N/A | Yes | Yes | Owner authentic content | High | **D** |
| `USYD-71` | Storage privacy & signed links | API | Highest | `In Review` | `s3_private` + roundtrip **PASS** on Forge | Object cross-prefix deny, public block, retention, rotation | AWS Admin | C | 1h | Now | Dec 29 20:00 | API #46–#48 | PASS | Yes | Yes (DPO) | Bucket policy + key rotation | Medium | **D** |
| `USYD-77` | Staging deploy & reversible migration protocol | API | Highest | `In Review` | 26 migrations Ran; scheduler/Redis/Supervisor live | Persistent cron, queue test job, staging backup/restore | Forge Ops | C | 2h | Now | Dec 29 20:00 | API #96 | PASS | Yes | No | Forge cron confirmation + DB restore | High | **C** |
| `USYD-78` | Documentation, operational bootstrap & ADRs | Delivery | Highest | `In Review` | All 11 ops docs + lock + runbooks merged | Cross-team sign-off & named approvers | Team review | F | 1h | Now | Dec 29 18:00 | Delivery #38 | PASS | No | Yes | Named approver sign-off | High | **B** |
| `USYD-80` | Cross-repo compatibility & published contracts | API/Web | Highest | `In Review` | OpenAPI `0.11.0` (`61` ops) published | Immutable artifact SHA256 + Web consumer pin | `USYD-743` | E | 1h | Now | Dec 28 18:00 | API #97 | PASS | No | No | Signed release artifact / Web pin PR | High | **B** |
| `USYD-84` | IAM: approve scope, OpenAPI & state-machine | API | High | `In Progress` | `IAM_REVIEW.md` + Sanctum live on staging | Formal IAM contract sign-off (guardian/OTP scope) | `USYD-809` | A/E | 2h | After `809` | TBD | API #74 | PASS | No | Yes | `USYD-809` legal/minors | Medium | **D** |
| `USYD-87` | GEO: approve scope, OpenAPI & state-machine | API | High | `In Progress` | `GEO_REVIEW.md` + `EG` market live | Formal market eligibility sign-off | `USYD-809` | A/E | 1h | After `809` | TBD | API #52/#84 | PASS | No | Yes | `USYD-809` market list | Medium | **D** |
| `USYD-88` | PROF: approve scope, OpenAPI & state-machine | API | High | `To Do` | Preferences PATCH live; full PROF unapproved | Draft & approve PROF contract | `USYD-84`, `809` | A/E | 3h | After `84` | TBD | — | N/A | No | Yes | Blocked by `USYD-84`/`809` | Medium | **D** |
| `USYD-89` | CURR: approve scope, OpenAPI & state-machine | API | High | `In Progress` | `CURR_REVIEW.md` + 3 programs live | Formal academic curriculum sign-off | `USYD-810` | A/E | 1h | After `810` | TBD | API #55/#84 | PASS | No | Yes | `USYD-810` Quran license | Medium | **D** |
| `USYD-90` | TCHR: approve scope, OpenAPI & state-machine | API | High | `In Progress` | `TCHR_REVIEW.md` + availability/admin CRUD live | Formal teacher onboarding approval | `USYD-809`, `810` | A/E | 1h | After `809` | TBD | API #77 | PASS | No | Yes | `USYD-809`/`810` | Medium | **D** |
| `USYD-92` | BOOK: approve scope, OpenAPI & state-machine | API | High | `In Progress` | Reserve/cancel/reschedule/attendance live | Approve full BOOK lifecycle incl. holds/makeup | `USYD-809`, `812` | A/E | 2h | After `812` | TBD | API #89/#90 | PASS | Yes | Yes | `USYD-809`/`812` | Medium | **D** |
| `USYD-93` | VIDEO: approve scope, OpenAPI & state-machine | API | High | `To Do` | Pure-PHP HS256 JWT (`roomRecord: false`) | Approve VIDEO contract & privacy rules | `USYD-811` | D/E | 2h | After `811` | TBD | API #92/#95 | PASS | Yes | Yes | `USYD-811` LiveKit DPA | High | **D** |
| `USYD-99` | PAY: approve scope, OpenAPI & state-machine | API | High | `In Progress` | Quote, sandbox, HMAC webhook, renew/cancel/refund live | Approve commercial PAY contract | `USYD-812` | A/E | 2h | After `812` | TBD | API #91 | PASS | Yes | Yes | `USYD-812` merchant/pricing | High | **D** |
| `USYD-112` | Web authenticated HTTP & typed OpenAPI SDK | Web | High | `In Review` | `mvp-client.ts` + proxy + live auth verified | Typed SDK + live host-only cookie proof + `0.11.0` pin | `USYD-80`, `814` | B/E | 1h | Now | Dec 28 18:00 | Web #44/#46 | PASS | Yes | No | Complete PR #46/#47 | High | **B** |
| `USYD-119` | Web release pipeline & staging preview | Web | High | `In Progress` | Forge auto-deploy + `verify-staging.mjs` 8/8 PASS | Exact-SHA preview + `noindex` + rollback ready | `USYD-77`, `814` | B/C | 1h | Now | Dec 28 20:00 | Web #44/#45 | PASS | Yes | No | Confirm final PR #46/#47 rollout | High | **B** |
| `USYD-361` | API `POST /api/v1/lessons/{lessonId}/join` | API | High | `In Progress` | JWT implemented (`roomRecord: false`), 15/15 local PASS | Approved VIDEO contract + 2-adult LiveKit PoC | `USYD-93`, `811` | D | 2h | After `811` | TBD | API #92/#95 | PASS | Yes | Yes | `USYD-93`/`811` + key rotation | High | **D** |
| `USYD-367` | API `POST /api/v1/payments/checkout` | API | High | `In Progress` | Canonical `/me/checkout` exists (OFF by default) | Approved merchant & checkout contract alias | `USYD-812`, `99` | A | 2h | After `812` | TBD | API #91 | PASS | Yes | Yes | `USYD-812` commercial approval | High | **D** |
| `USYD-514` | UX-PUBLIC-001: Marketing Home | Web | High | `In Progress` | Live staging `200`, AR/EN visual inspected | Final authentic media + tagline + approved copy | `USYD-65`, `810` | D | Owner | After `65` | TBD | Web #21 | PASS | Yes | Yes | `USYD-65`/`810` | High | **D** |
| `USYD-515` | UX-PUBLIC-002: Programs Directory | Web | High | `In Progress` | Live catalog strip renders 3 EG plans on staging | Final academic copy + remove preview-only notice post-approval | `USYD-65`, `344` | D | Owner | After `65` | TBD | Web #45 | PASS | Yes | Yes | `USYD-65`/`810`/`812` | High | **D** |
| `USYD-516` | UX-PUBLIC-003: Program Detail | Web | High | `In Progress` | Live staging `200` (3 tracks) | API-backed detail + authentic media | `USYD-65`, `345` | D | Owner | After `65` | TBD | Web #39/#40 | PASS | Yes | Yes | `USYD-65`/`810` | High | **D** |
| `USYD-528` | UX-AUTH-003: Login | Web | High | `In Progress` | Closed notice active; `browser-login-form.tsx` built | Enable live login UI post-gate + interactive staging test | `USYD-112`, `814` | B | 2h | After `814` | Dec 29 18:00 | Web #23/#35 | PASS | Yes | Yes | Closed-login gate until sign-off | Medium | **C** |
| `USYD-809` | Gate: legal identity, markets, minors & privacy | Delivery | High | `To Do` | Documented in owner register | Signed legal notice, eligible markets, PDPL/minors | Legal counsel | F | Owner | Pending | TBD | — | N/A | No | Yes | Owner / Legal | High | **D** |
| `USYD-810` | Gate: Quran licence, competition, age, tagline, badges | Delivery | High | `To Do` | Documented in owner register | Written Mushaf license + scholarly sign-off | Academic lead | F | Owner | Pending | TBD | — | N/A | No | Yes | Owner / Academic | High | **D** |
| `USYD-811` | Gate: LiveKit vendor, region, DPA & PoC | Delivery | High | `To Do` | Cloud project exists; keys need rotation | Rotated keys, signed DPA, 2-adult PoC (`roomRecord: false`) | Vendor/Privacy | D | Owner | After rotation | Dec 29 22:00 | — | N/A | Yes | Yes | Key rotation + DPA + PoC | Medium | **D** |
| `USYD-812` | Gate: commercial price books, merchant, refunds | Delivery | High | `To Do` | Pilot EGP plans seeded; charging OFF | Approved gateway, final prices, VAT/refund terms | Finance/Owner | F | Owner | Pending | TBD | — | N/A | No | Yes | Owner / Finance | High | **D** |
| `USYD-813` | Gate: support staffing & break-glass safeguarding | Delivery | High | `To Do` | Audit triggers verified locally | Named support rota, SLAs, escalation runbook | Ops/Owner | F | Owner | Pending | Dec 29 20:00 | — | N/A | No | Yes | Owner / Operations | High | **D** |
| `USYD-814` | First-party staging Web/API ingress & host-only session | API/Web | Highest | `In Progress` | **Host-only cookies & live register/login/logout/403 PASS on staging** | Independent review + live staging proof | Forge env | B/C | 0.5h | Done tech | Dec 28 16:00 | Web #44 | PASS | **PASS** | Review | Independent review sign-off | High | **B** |

---

## 2. Mutually Exclusive Forecast Reconciliation (`28` Release-Related Issues)

| Category | Count | Keys |
|---|---:|---|
| **A. Verified `Done`** | **`0`** | *(note: `6` labeled critical issues + `USYD-348`/`482` are already `Done` outside this `28`-issue unresolved set)* |
| **B. Expected `Done` by Dec 30** | **`5`** | `USYD-78`, `USYD-80`, `USYD-112`, `USYD-119`, `USYD-814` |
| **C. At risk (operational/gate)** | **`2`** | `USYD-77`, `USYD-528` |
| **D. Owner / Vendor / Operator blocked** | **`21`** | `USYD-64`, `65`, `71`, `84`, `87`, `88`, `89`, `90`, `92`, `93`, `99`, `361`, `367`, `514`, `515`, `516`, `809`, `810`, `811`, `812`, `813` |
| **E. Deferred from Dec MVP** | **`0`** | *(Post-MVP backlog tracked separately in `JIRA_RECONCILIATION_717.md`)* |
| **F. Flutter-owned** | **`0`** | *(`50` separate unresolved `flutter`-labeled tickets outside this `28`-item table)* |
| **Total Reconciled** | **`28`** | **`0 + 5 + 2 + 21 + 0 + 0 = 28` (100% exact match)** |

---

## 3. Three-Scenario Forecast Through December 30, 2026 (`USYD` Project Total = `815`)

Mathematical identity enforced: `Expected Unresolved = 815 - Expected Total Done` (assuming `0` newly created issues; `134` `Done` / `681` unresolved baseline today).

| Metric | Conservative (No new owner approvals) | Expected (Routine ops + review closed) | Accelerated (Key rotation + LiveKit PoC + pilot approvals) |
|---|---:|---:|---:|
| **New `Done` tickets (Dec 28–30)** | `+3` | `+7` (`B` + `C`) | `+15` (`B` + `C` + `71`, `811`, `813`, `93`, `361`, `64`, etc.) |
| **Expected Total `Done`** | **`137`** | **`141`** | **`149`** |
| **Expected Total Unresolved** | **`678`** | **`674`** | **`666`** |
| **Expected `launch-dec2026-critical` Unresolved** | **`22`** | **`19`** | **`13`** |
| **Expected Externally Blocked** | **`21`** | **`21`** | **`14`** |
| **Working Product Readiness** | Staging auth + catalog + local 15/15 E2E verified | Full closed-pilot candidate ready (no live charging/minors/recording) | Invited adult-only Egypt closed pilot live w/ LiveKit PoC |
| **Main Risks** | Unrotated keys; delayed Forge cron/restore proof | `USYD-528` closed-login gate remains until review | Legal/commercial/academic approvals (`USYD-809`, `810`, `812`) take > 48h |

> **Honesty statement:** The remaining `~666–678` unresolved Jira tickets include `33` Epics, `50` Flutter-owned tickets, `85+` Post-MVP stories, and future-sprint feature scope. **They cannot and should not be claimed complete in 3 days.** Target is a **verified MVP release candidate** by `2026-12-29 23:59 Africa/Cairo`.
