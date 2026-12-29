# Usayd Academy — Admin Dashboard Readiness Report

**Jira read:** 2026-12-29T17:20Z (JQL: `project = USYD AND key in (USYD-586, USYD-587, USYD-588, USYD-589, USYD-590, USYD-591, USYD-592, USYD-593, USYD-594, USYD-595, USYD-596, USYD-597, USYD-598, USYD-599, USYD-600, USYD-601, USYD-602, USYD-603, USYD-604, USYD-605, USYD-606, USYD-607, USYD-608, USYD-609, USYD-610, USYD-611, USYD-612, USYD-613, USYD-614, USYD-615, USYD-616, USYD-617, USYD-618, USYD-619, USYD-620, USYD-621, USYD-622, USYD-623, USYD-624, USYD-625, USYD-626) ORDER BY key ASC`; 41 distinct keys).  
**Source pin:** `usayd-web` main @ `c69e12e4257ed67584c87b8f0e84909ee5301bcf`.

## Evidence boundary

All 41 tickets are **To Do** in live Jira. Parallel implementation does not change Jira status. At the pinned commit the only admin page is `src/app/admin/page.tsx`, rendering `AdminConsole`. That component has feature-flag controls, queue metrics and `AdminOperationsTabs` with users, teachers, programs, pricing-plans, bookings, subscriptions, payments, reports and audit-events. These are partial related features, not proof of each canonical production screen or authenticated staging acceptance.

| Jira key | Canonical screen (Jira summary) | Jira status | Pinned source evidence / gap |
|---|---|---|---|
| [USYD-586](https://mykholy.atlassian.net/browse/USYD-586) | UX-ADMIN-001: Executive Dashboard | To Do | `/admin` operation console and nine tabs; not full executive KPI dashboard. |
| [USYD-587](https://mykholy.atlassian.net/browse/USYD-587) | UX-ADMIN-002: Learner Directory | To Do | Related `/admin` users tab; full learner directory acceptance unverified. |
| [USYD-588](https://mykholy.atlassian.net/browse/USYD-588) | UX-ADMIN-003: Learner 360 | To Do | Related users tab only; no dedicated Learner 360 route verified. |
| [USYD-589](https://mykholy.atlassian.net/browse/USYD-589) | UX-ADMIN-004: Guardian Consent Queue | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-590](https://mykholy.atlassian.net/browse/USYD-590) | UX-ADMIN-005: Staff & Permissions | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-591](https://mykholy.atlassian.net/browse/USYD-591) | UX-ADMIN-006: Teacher Recruitment | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-592](https://mykholy.atlassian.net/browse/USYD-592) | UX-ADMIN-007: Teacher Management | To Do | Related `/admin` teachers tab; independent management-screen acceptance unverified. |
| [USYD-593](https://mykholy.atlassian.net/browse/USYD-593) | UX-ADMIN-008: Teacher Profile Admin | To Do | Related teachers tab only; no dedicated profile route verified. |
| [USYD-594](https://mykholy.atlassian.net/browse/USYD-594) | UX-ADMIN-009: Teacher Contract Builder | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-595](https://mykholy.atlassian.net/browse/USYD-595) | UX-ADMIN-010: Teacher Shift Planner | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-596](https://mykholy.atlassian.net/browse/USYD-596) | UX-ADMIN-011: Programs CMS | To Do | Related `/admin` programs tab; full CMS acceptance unverified. |
| [USYD-597](https://mykholy.atlassian.net/browse/USYD-597) | UX-ADMIN-012: Quran Content Sources | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-598](https://mykholy.atlassian.net/browse/USYD-598) | UX-ADMIN-013: Question Bank Manager | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-599](https://mykholy.atlassian.net/browse/USYD-599) | UX-ADMIN-014: Assessment Rubrics | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-600](https://mykholy.atlassian.net/browse/USYD-600) | UX-ADMIN-015: Bookings Operations | To Do | Related `/admin` bookings tab; full operations acceptance unverified. |
| [USYD-601](https://mykholy.atlassian.net/browse/USYD-601) | UX-ADMIN-016: Live Lessons Monitor | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-602](https://mykholy.atlassian.net/browse/USYD-602) | UX-ADMIN-017: Conference Provider Registry | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-603](https://mykholy.atlassian.net/browse/USYD-603) | UX-ADMIN-018: Attendance & Makeups | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-604](https://mykholy.atlassian.net/browse/USYD-604) | UX-ADMIN-019: Payments & Invoices | To Do | Related `/admin` payments/subscriptions tabs; invoice workflow not demonstrated. |
| [USYD-605](https://mykholy.atlassian.net/browse/USYD-605) | UX-ADMIN-020: Packages & Promotions | To Do | Related `/admin` pricing-plans tab; promotions workflow not demonstrated. |
| [USYD-606](https://mykholy.atlassian.net/browse/USYD-606) | UX-ADMIN-021: Payroll Calculations | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-607](https://mykholy.atlassian.net/browse/USYD-607) | UX-ADMIN-022: Payroll Approval | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-608](https://mykholy.atlassian.net/browse/USYD-608) | UX-ADMIN-023: AI Learning Control | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-609](https://mykholy.atlassian.net/browse/USYD-609) | UX-ADMIN-024: Session Policy Review | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-610](https://mykholy.atlassian.net/browse/USYD-610) | UX-ADMIN-025: Competition Templates | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-611](https://mykholy.atlassian.net/browse/USYD-611) | UX-ADMIN-026: Contest Builder Wizard | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-612](https://mykholy.atlassian.net/browse/USYD-612) | UX-ADMIN-027: Competitions List | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-613](https://mykholy.atlassian.net/browse/USYD-613) | UX-ADMIN-028: Competition Control Room | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-614](https://mykholy.atlassian.net/browse/USYD-614) | UX-ADMIN-029: Judge Assignments | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-615](https://mykholy.atlassian.net/browse/USYD-615) | UX-ADMIN-030: Leaderboard & Publish | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-616](https://mykholy.atlassian.net/browse/USYD-616) | UX-ADMIN-031: Contest Appeals | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-617](https://mykholy.atlassian.net/browse/USYD-617) | UX-ADMIN-032: Contest Rewards & Certificates | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-618](https://mykholy.atlassian.net/browse/USYD-618) | UX-ADMIN-033: CRM Pipeline | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-619](https://mykholy.atlassian.net/browse/USYD-619) | UX-ADMIN-034: Campaign Analytics | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-620](https://mykholy.atlassian.net/browse/USYD-620) | UX-ADMIN-035: Support Center | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-621](https://mykholy.atlassian.net/browse/USYD-621) | UX-ADMIN-036: Safeguarding Incident Queue | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-622](https://mykholy.atlassian.net/browse/USYD-622) | UX-ADMIN-037: Recorded Content Library | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-623](https://mykholy.atlassian.net/browse/USYD-623) | UX-ADMIN-038: Notification Center | To Do | Dedicated screen not verified in pinned route tree; inspect implementation and acceptance separately. |
| [USYD-624](https://mykholy.atlassian.net/browse/USYD-624) | UX-ADMIN-039: Reports and KPI Explorer | To Do | Related reports tab; full reports/KPI explorer not demonstrated. |
| [USYD-625](https://mykholy.atlassian.net/browse/USYD-625) | UX-ADMIN-040: Audit Trail | To Do | Related `/admin` audit-events tab; full audit-screen acceptance unverified. |
| [USYD-626](https://mykholy.atlassian.net/browse/USYD-626) | UX-ADMIN-041: Settings & Feature Flags | To Do | `/admin` feature flag controls (reason/confirmation) and queue metrics; full settings screen not demonstrated. |

No ticket transitions performed here. Before closing any screen, verify canonical design/states, AR/EN responsive behavior, API permissions and actual authenticated staging acceptance; require operational sign-off where applicable. See [API integration matrix](API_WEB_INTEGRATION_MATRIX.md) for operation-level evidence.
