# Usayd Academy — Live Jira Reconciliation (`USYD-78`)

**Updated:** `2026-12-29`  
**Query Method:** Paginated `POST /rest/api/3/search/jql` (`nextPageToken` loop, `pages_fetched: 9`, **zero `approximate-count`**)  
**Code Baselines Inspected (Read-Only):** `usayd-api` @ `6feb0ddaf2c0becd001db46fbfb99c84994e5723` (`0.18.0`, `79` ops), `usayd-web` @ `c69e12e4257ed67584c87b8f0e84909ee5301bcf`, `usayd-flutter` @ `ffb133be55cb3f1c5fcc19f8df6c780be9065bc4` (read-only, untouched)

---

## 1. Exact Live Project Totals (`815` Issues)

| Dimension | Breakdown | Total |
|---|---|---:|
| **By Status** | `Done`: `138` · `In Review`: `11` · `In Progress`: `23` · `To Do`: `643` | **`815`** |
| **By Issue Type** | `Epic`: `33` · `Story`: `606` · `Task`: `142` · `Subtask`: `34` | **`815`** |
| **By Priority** | `Highest`: `18` · `High`: `626` · `Medium`: `171` | **`815`** |
| **Unresolved** | `815 - 138 = 677` (`33` Epics + `644` non-Epics) | **`677`** |
| **`launch-dec2026-critical`** | `Done`: `6` · Unresolved: `24` | **`30`** |
| **`flutter`-labeled (Read-Only)** | `Done`: `58` · Unresolved: `46` (untouched) | **`104`** |

---

## 2. Corrective Audit of Mislinked Screen Tickets (`USYD-529`, `531`, `532`, `533`, `535`)

Previously posted inaccurate comments (`10829`–`10833`) were deleted and replaced with factual audit corrections (`10834`–`10838`). None of these 5 tickets were transitioned out of `To Do`:

| Jira Key | Actual Jira Summary | Mislinked PR(s) | Corrected Status & Fact |
|---|---|---|---|
| `USYD-529` | `UX-AUTH-004: Password Recovery — Next.js production screen` | Web PR `#50`, `#61` (Registration & profile/booking hardening) | `To Do` — No `/forgot-password` or `/reset-password` screen exists on `usayd-web` `main` (`c69e12e4`). Correction comment `10834`. |
| `USYD-531` | `UX-LEARNER-001: Learner Home — Next.js production screen` | Web PR `#53`, `#63` (Admin Operations console/tabs) | `To Do` — PR `#53`/`#63` belong to Admin screens (`USYD-586..626`). `/learner` (`LearnerDashboard`) exists on `main` via learner PRs (`#56`). Correction comment `10835`. |
| `USYD-532` | `UX-LEARNER-002: My Learning Profile — Next.js production screen` | Web PR `#56` (progress card), `#59` (portal CSS polish) | `To Do` — Dedicated `/learner/profile` screen is in unmerged Track 4B PR `#67`. Correction comment `10836`. |
| `USYD-533` | `UX-LEARNER-003: Programs Discover — Next.js production screen` | Web PR `#62` (Teacher portal E2E hardening) | `To Do` — Public `/programs` exists on `main` (`USYD-515`); learner discovery filters remain `To Do`. Correction comment `10837`. |
| `USYD-535` | `UX-LEARNER-005: Teachers Discover — Next.js production screen` | Web PR `#64` (Multi-role Playwright E2E suite) | `To Do` — `/teachers` directory is in unmerged Track 4A PR `#69` (API `GET /api/v1/teachers` landed in `0.18.0` PR `#117`). Correction comment `10838`. |

---

## 3. Readiness Companion Reports

- **41 Admin Screens (`USYD-586..626`):** [ADMIN_DASHBOARD_READINESS.md](ADMIN_DASHBOARD_READINESS.md)
- **58 Student & Teacher Screens (`USYD-528..585`):** [WEB_SCREEN_READINESS_MATRIX.md](WEB_SCREEN_READINESS_MATRIX.md)
