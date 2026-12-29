# Usayd Academy — Project Status

**Verified baseline:** `2026-12-29` (Dec 29 Swarm Final Checkpoint & Live Staging Reconciliation)  
**Target release candidate (RC):** `2026-12-29 23:59 Africa/Cairo` (`21:59 UTC`)  
**Repositories (independent, non-monorepo):**
- `mykholy/usayd-api` — `main` @ `6feb0ddaf2c0becd001db46fbfb99c84994e5723` (`OpenAPI 0.18.0`, `79` operations, `30` migrations, `23` PRs merged)
- `mykholy/usayd-web` — `main` @ `c69e12e4257ed67584c87b8f0e84909ee5301bcf` (`17` PRs merged)
- `mykholy/usayd-delivery` — `main` @ `eda25998f95775d6250d14a02ae23654738f25ad` (`3` PRs merged)
- `mykholy/usayd-flutter` — `main` @ `ffb133be55cb3f1c5fcc19f8df6c780be9065bc4` (read-only; owned by mobile owner, untouched)

---

## 1. Exact Jira Reconciliation (Live Query `2026-12-29`)

Live query against `project = USYD ORDER BY key ASC` returned **815 issues** (`USYD-1` through `USYD-815`, **0 missing keys**).

| Cohort | Key Range | Count | Breakdown |
|---|---|---:|---|
| Original spec import | `USYD-1` .. `USYD-740` | `740` | `33` Epics + `101` Tasks + `606` Stories (**`707`** non-Epic tasks/stories + `33` Epics) |
| Post-import additions | `USYD-741` .. `USYD-815` | `75` | `41` Tasks + `34` Subtasks |
| **Total live issues** | `USYD-1` .. `USYD-815` | **`815`** | `33` Epics, `142` Tasks, `606` Stories, `34` Subtasks |

### Live Status & Scope Totals (`2026-12-29`)

| Metric | Count | Notes |
|---|---:|---|
| **Done** | **`138`** | Includes core API (#100–#122), Web (#49–#65), and Delivery (#41–#43) |
| **Unresolved (`!= Done`)** | **`677`** | `815 - 138 = 677` = `33` Epics + `644` non-Epics |
| — `To Do` | `643` | Includes `33` Epics and owner/external gates `USYD-809..813` |
| — `In Progress` | `23` | Active engineering items |
| — `In Review` | `11` | In review items |
| **Flutter read-only (unresolved)** | `50` | Exact `flutter` label (mobile owner scope; untouched) |
| **`launch-dec2026-critical` label** | `30` | `6` Done, `24` unresolved |

> **Jira transition discipline:** Live Jira statuses above are intentionally unchanged pending owner/operator sign-off and real staging deployment proof. Engineering verification evidence is recorded in `ops/QA_REPORT.md` and `ops/API_STATUS.md`.

---

## 2. Phase F Go / No-Go Decision Matrix (`2026-12-29`)

| Area | Status | Evidence / Remaining Gate |
|---|---|---|
| **MVP Engineering (API + Web)** | **GO (Verified)** | `usayd-api` `6feb0dd`: `292+` tests PASS, OpenAPI `0.18.0` (`79` ops). `usayd-web` `c69e12e`: lint/typecheck/build PASS, 122 unit tests, Playwright E2E suites. |
| **Real Staging Deployment & Recovery** | **VERIFIED (Staging)** | `USYD-64`, `USYD-77`, `USYD-814`: staging deploy matching `main`, revision headers verified (`53a0014` / `6feb0dd`), negative RBAC 401s, security headers PASS. |
| **Storage Privacy / AWS IAM** | **NO-GO (External Gate)** | `USYD-71`: production/staging IAM cross-prefix deny, bucket public-access block, retention, and DPO proof pending. |
| **Owner / Specialist Release Gates** | **NO-GO (Owner Only)** | `USYD-809` (legal/minors/privacy), `USYD-810` (academic/Quran license), `USYD-811` (LiveKit DPA/PoC), `USYD-812` (pricing/refunds/merchant), `USYD-813` (support/safeguarding), `USYD-65` (40 authentic content slots). |
| **Live Checkout / Minors / Recording** | **Explicitly Disabled** | `POST /api/v1/me/checkout-quotes` returns `checkout_enabled: false`. No real charging, minors activation, or LiveKit recording permitted. |
| **Flutter Mobile (`usayd-flutter`)** | **Out of Scope (Read-Only)** | `main` @ `ffb133b`; untouched (`50` unresolved `flutter` issues owned by mobile owner). |

---

## 3. Verified Repository Baselines & PR Summary

| Repository | Main Branch SHA | Implemented Contract / Version | Merged PR Count | Key Deliverables |
|---|---|---|---:|---|
| **`usayd-api`** | `6feb0ddaf2c0becd001db46fbfb99c84994e5723` | OpenAPI `0.18.0` (`79` ops) | 23 PRs (#100–#122) | Classroom session, evaluation rubric, payments checkout & receipts, admin operations, public teacher directory & availability, data integrity invariants |
| **`usayd-web`** | `c69e12e4257ed67584c87b8f0e84909ee5301bcf` | Pinned `0.18.0` | 17 PRs (#49–#65) | Learner progress dashboard, teacher portal workflows, classroom LiveKit UI, portal visual polish, admin operations console, E2E journey tests |
| **`usayd-delivery`** | `eda25998f95775d6250d14a02ae23654738f25ad` | Operational Runbooks & Overlay | 3 PRs (#41–#43) | Live delivery state, automation scripts, staging runbook, execution lock |
| **`usayd-flutter`** | `ffb133be55cb3f1c5fcc19f8df6c780be9065bc4` | Read-only target | 0 PRs | Flutter parity guidance and contract handoff notes (`ops/FLUTTER_CONTRACT_HANDOFF.md`) |
