# Usayd Academy — Admin Dashboard Readiness Report

**Generated:** `2026-12-29`  
**Scope:** Admin portal console & operations tickets (`USYD-586` through `USYD-626`), currently under parallel active implementation in `usayd-web` (Tracks 3A and 3B).

---

## 1. Admin Management Routes & Ticket Status Audit

| Ticket Range / Area | Description / Route | Actual Codebase State (`usayd-web` `main` @ `c69e12e`) | Jira Status |
|---|---|---|---|
| `USYD-586` | `/admin` Executive Dashboard | Initial admin shell & booking/teacher/program/finance stubs present; active Track 3A implementation underway | `In Progress` |
| `USYD-587..590` | `/admin/users` Learner & Staff Directory | API endpoints (`GET /api/v1/admin/users`, `PATCH /api/v1/admin/users/{id}`) ready; UI integration active in Track 3A | `In Progress` |
| `USYD-592..593` | `/admin/teachers` Teacher Directory CMS | API endpoints ready; UI page `/admin/teachers/page.tsx` scaffolded; Track 3B active | `In Progress` |
| `USYD-596`, `605` | `/admin/programs` Programs & Pricing | API endpoints ready; UI page `/admin/programs/page.tsx` scaffolded; Track 3B active | `In Progress` |
| `USYD-600..603` | `/admin/bookings` Bookings & Live Lessons | API endpoints ready; UI page `/admin/bookings/page.tsx` scaffolded; Track 3B active | `In Progress` |
| `USYD-604`, `624` | `/admin/finance` Subscriptions & Refunds | API endpoints ready (`GET /admin/payments`, `POST /admin/payments/{id}/refund-decision`); Track 3B active | `In Progress` |
| `USYD-625` | `/admin/audit` Audit Trail | API endpoint ready (`GET /api/v1/admin/audit-events`); Track 3A active | `In Progress` |
| `USYD-626` | `/admin/settings` Feature Flags & Metrics | API endpoint ready (`GET /api/v1/queue/metrics`); Track 3A active | `In Progress` |

*Note: None of these 41 admin tickets are marked `Done` prematurely; they are accurately tracked as `In Progress` pending completion of parallel implementation Tracks 3A and 3B.*
