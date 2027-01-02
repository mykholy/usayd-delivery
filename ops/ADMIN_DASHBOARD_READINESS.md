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

# Usayd Academy — Admin Dashboard Readiness Matrix (`USYD-586`..`USYD-626`, `41` Screens)

**Updated:** `2026-12-29`  
**Verified Against:** `mykholy/usayd-web` `origin/main` @ `c69e12e4257ed67584c87b8f0e84909ee5301bcf` & `mykholy/usayd-api` `origin/main` @ `6feb0ddaf2c0becd001db46fbfb99c84994e5723` (`0.18.0`)

> **Truthfulness Rule:** On `usayd-web` `origin/main` (`c69e12e4`), only the unified `/admin` route (`src/app/admin/page.tsx` -> `AdminConsole` + `AdminOperationsTabs`) exists. Dedicated routes (`/admin/users`, `/admin/teachers`, `/admin/programs`, `/admin/bookings`, `/admin/finance`, `/admin/audit`, `/admin/settings`) are in **unmerged** Track 3A (PR `#68`) and Track 3B (PR `#66`) and are marked honestly as pending.

| Jira Key | Jira Status | Screen ID & Title | `usayd-web` `origin/main` (`c69e12e4`) Status | `main` File(s) | Notes / Pending Track |
|---|---|---|---|---|---|
| `USYD-586` | `To Do` | [USYD-T0546] UX-ADMIN-001: Executive Dashboard | Partial on `main` (Track 3A PR #68 Pending) | `/admin` (`AdminConsole`) | Queue metrics & flags on `main`; `GET /admin/summary` executive KPIs in open PR #68 |
| `USYD-587` | `To Do` | [USYD-T0547] UX-ADMIN-002: Learner Directory | Partial on `main` (Track 3A PR #68 Pending) | `/admin` (`AdminOperationsTabs` Users tab) | Users table on `main`; dedicated `/admin/users` + `PATCH /admin/users/{id}` in open PR #68 |
| `USYD-588` | `To Do` | [USYD-T0548] UX-ADMIN-003: Learner 360 | Not Implemented on `main` (In Progress — Track 3A PR #68) | None | Learner 360 drawer/view is in open PR #68 |
| `USYD-589` | `To Do` | [USYD-T0549] UX-ADMIN-004: Guardian Consent Queue | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-590` | `To Do` | [USYD-T0550] UX-ADMIN-005: Staff & Permissions | Not Implemented on `main` (In Progress — Track 3A PR #68) | None | Staff & Permissions (`GET /admin/roles`) is in open PR #68 |
| `USYD-591` | `To Do` | [USYD-T0551] UX-ADMIN-006: Teacher Recruitment | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-592` | `To Do` | [USYD-T0552] UX-ADMIN-007: Teacher Management | Partial on `main` (Track 3B PR #66 Pending) | `/admin` (`AdminOperationsTabs` Teachers tab) | Teachers table/edit on `main`; dedicated `/admin/teachers` + create form in open PR #66 |
| `USYD-593` | `To Do` | [USYD-T0553] UX-ADMIN-008: Teacher Profile Admin | Partial on `main` (Track 3B PR #66 Pending) | `/admin` (`AdminOperationsTabs` Teachers tab) | Teacher profile edit on `main`; enhanced admin view in open PR #66 |
| `USYD-594` | `To Do` | [USYD-T0554] UX-ADMIN-009: Teacher Contract Builder | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-595` | `To Do` | [USYD-T0555] UX-ADMIN-010: Teacher Shift Planner | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-596` | `To Do` | [USYD-T0556] UX-ADMIN-011: Programs CMS | Partial on `main` (Track 3B PR #66 Pending) | `/admin` (`AdminOperationsTabs` Programs tab) | Programs table/edit on `main`; dedicated `/admin/programs` + create form in open PR #66 |
| `USYD-597` | `To Do` | [USYD-T0557] UX-ADMIN-012: Quran Content Sources | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-598` | `To Do` | [USYD-T0558] UX-ADMIN-013: Question Bank Manager | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-599` | `To Do` | [USYD-T0559] UX-ADMIN-014: Assessment Rubrics | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-600` | `To Do` | [USYD-T0560] UX-ADMIN-015: Bookings Operations | Partial on `main` (Track 3B PR #66 Pending) | `/admin` (`AdminOperationsTabs` Bookings tab) | Bookings table on `main`; dedicated `/admin/bookings` + filters in open PR #66 |
| `USYD-601` | `To Do` | [USYD-T0561] UX-ADMIN-016: Live Lessons Monitor | Partial on `main` (Track 3B PR #66 Pending) | `/admin` (`AdminOperationsTabs` Bookings tab) | Live lessons monitor in open PR #66 |
| `USYD-602` | `To Do` | [USYD-T0562] UX-ADMIN-017: Conference Provider Registry | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-603` | `To Do` | [USYD-T0563] UX-ADMIN-018: Attendance & Makeups | Partial on `main` (Track 3B PR #66 Pending) | `/admin` (`AdminOperationsTabs` Reports/Bookings) | Attendance & makeups view in open PR #66 |
| `USYD-604` | `To Do` | [USYD-T0564] UX-ADMIN-019: Payments & Invoices | Partial on `main` (Track 3B PR #66 Pending) | `/admin` (`AdminOperationsTabs` Payments/Subs tabs) | Payments/Subscriptions tables on `main`; `/admin/finance` + refund decision in open PR #66 |
| `USYD-605` | `To Do` | [USYD-T0565] UX-ADMIN-020: Packages & Promotions | Partial on `main` (Track 3B PR #66 Pending) | `/admin` (`AdminOperationsTabs` Pricing Plans tab) | Pricing plans table/edit on `main`; `/admin/programs` plans tab in open PR #66 |
| `USYD-606` | `To Do` | [USYD-T0566] UX-ADMIN-021: Payroll Calculations | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-607` | `To Do` | [USYD-T0567] UX-ADMIN-022: Payroll Approval | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-608` | `To Do` | [USYD-T0568] UX-ADMIN-023: AI Learning Control | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-609` | `To Do` | [USYD-T0569] UX-ADMIN-024: Session Policy Review | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-610` | `To Do` | [USYD-T0570] UX-ADMIN-025: Competition Templates | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-611` | `To Do` | [USYD-T0571] UX-ADMIN-026: Contest Builder Wizard | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-612` | `To Do` | [USYD-T0572] UX-ADMIN-027: Competitions List | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-613` | `To Do` | [USYD-T0573] UX-ADMIN-028: Competition Control Room | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-614` | `To Do` | [USYD-T0574] UX-ADMIN-029: Judge Assignments | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-615` | `To Do` | [USYD-T0575] UX-ADMIN-030: Leaderboard & Publish | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-616` | `To Do` | [USYD-T0576] UX-ADMIN-031: Contest Appeals | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-617` | `To Do` | [USYD-T0577] UX-ADMIN-032: Contest Rewards & Certificates | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-618` | `To Do` | [USYD-T0578] UX-ADMIN-033: CRM Pipeline | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-619` | `To Do` | [USYD-T0579] UX-ADMIN-034: Campaign Analytics | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-620` | `To Do` | [USYD-T0580] UX-ADMIN-035: Support Center | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-621` | `To Do` | [USYD-T0581] UX-ADMIN-036: Safeguarding Incident Queue | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-622` | `To Do` | [USYD-T0582] UX-ADMIN-037: Recorded Content Library | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-623` | `To Do` | [USYD-T0583] UX-ADMIN-038: Notification Center | Not Implemented on `main` (Post-MVP / Future Scope) | None | Requires post-MVP backend & owner/legal scope (payroll, AI, contests, safeguarding, CMS) |
| `USYD-624` | `To Do` | [USYD-T0584] UX-ADMIN-039: Reports and KPI Explorer | Partial on `main` (Track 3B PR #66 Pending) | `/admin` (`AdminOperationsTabs` Reports tab) | Lesson reports table on `main`; KPI/finance view in open PR #66 |
| `USYD-625` | `To Do` | [USYD-T0585] UX-ADMIN-040: Audit Trail | Partial on `main` (Track 3A PR #68 Pending) | `/admin` (`AdminOperationsTabs` Audit Events tab) | Audit events table on `main`; dedicated `/admin/audit` + filters in open PR #68 |
| `USYD-626` | `To Do` | [USYD-T0586] UX-ADMIN-041: Settings & Feature Flags | Partial on `main` (Track 3A PR #68 Pending) | `/admin` (`AdminConsole` Feature Flags) | Feature flags toggle + reason on `main`; dedicated `/admin/settings` in open PR #68 |

**Reconciled Totals (`41` Admin Screens):** `13` Partial on `main` (`/admin` tabs, dedicated routes in open PRs `#66`/`#68`), `28` Not Implemented on `main` (`0` marked `Verified/PASS` until Track 3A/3B PRs pass CI and merge).
