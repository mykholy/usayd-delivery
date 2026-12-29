# Usayd Academy — Truthful Jira Reconciliation & Traceability Report

**Read:** 2026-12-29T17:20Z  
**Jira Site:** https://mykholy.atlassian.net  
**Query:** `project = USYD ORDER BY key ASC` (all pages; 815 distinct keys USYD-1–815).

| Status | Count | Percentage |
|---|---:|---:|
| Done | 138 | 16.9% |
| To Do | 643 | 78.9% |
| In Progress | 23 | 2.8% |
| In Review | 11 | 1.3% |
| Total unresolved | 677 | 83.1% |

- Launch-critical label: 30 total, 6 Done, 24 unresolved.
- Flutter label: 104 issues; read-only for full-stack operators (not all 104 are unresolved).
- All 41 admin keys USYD-586–626: To Do at read time. Active implementation is not the Jira status.

## Exact screen mapping corrections

| Jira key | Canonical screen | Actual Jira status |
|---|---|---|
| [USYD-589](https://mykholy.atlassian.net/browse/USYD-589) | UX-ADMIN-004: Guardian Consent Queue | To Do |
| [USYD-602](https://mykholy.atlassian.net/browse/USYD-602) | UX-ADMIN-017: Conference Provider Registry | To Do |
| [USYD-624](https://mykholy.atlassian.net/browse/USYD-624) | UX-ADMIN-039: Reports and KPI Explorer | To Do |
| [USYD-514](https://mykholy.atlassian.net/browse/USYD-514) | UX-PUBLIC-001: Marketing Home | In Progress |
| [USYD-515](https://mykholy.atlassian.net/browse/USYD-515) | UX-PUBLIC-002: Programs Directory | In Progress |
| [USYD-516](https://mykholy.atlassian.net/browse/USYD-516) | UX-PUBLIC-003: Program Detail | In Progress |
| [USYD-528](https://mykholy.atlassian.net/browse/USYD-528) | UX-AUTH-003: Login | In Progress |
| [USYD-529](https://mykholy.atlassian.net/browse/USYD-529) | UX-AUTH-004: Password Recovery | To Do |
| [USYD-531](https://mykholy.atlassian.net/browse/USYD-531) | UX-LEARNER-001: Learner Home | To Do |
| [USYD-532](https://mykholy.atlassian.net/browse/USYD-532) | UX-LEARNER-002: My Learning Profile | To Do |
| [USYD-533](https://mykholy.atlassian.net/browse/USYD-533) | UX-LEARNER-003: Programs Discover | To Do |
| [USYD-535](https://mykholy.atlassian.net/browse/USYD-535) | UX-LEARNER-005: Teachers Discover | To Do |

Use the [admin readiness audit](ADMIN_DASHBOARD_READINESS.md) and [web screen readiness audit](WEB_SCREEN_READINESS_MATRIX.md) for the explicit distinction between Jira and pinned source. [API inventory](API_MASTER_INVENTORY.md) records 79 implemented ops, 122 draft-design ops and 50 active web UI mappings per merged PR #46, not a statement of deployed staging SHA. No ticket transitions, specialist sign-offs or pilot/public cutover performed by this reconciliation.
