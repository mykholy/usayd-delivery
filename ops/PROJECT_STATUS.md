# Usayd Academy — Project Status

**Verified baseline:** `2026-12-27` (read-only live Jira Cloud REST v3 + GitHub CLI inspection)  
**Target release candidate (RC):** `2026-12-29 23:59 Africa/Cairo` (`21:59 UTC`)  
**Repositories (independent, non-monorepo):** `mykholy/usayd-api` (`main` @ `ddf33a1`), `mykholy/usayd-web` (`main` @ `b0d4794`), `mykholy/usayd-flutter` (read-only; owned by mobile owner), `mykholy/usayd-delivery` (`main` @ `e562522`).

---

## 1. Exact Jira Reconciliation (`707` vs `717`)

Live query against `project = USYD ORDER BY key ASC` returned **815 issues** (`USYD-1` through `USYD-815`, **0 missing keys**).

| Cohort | Key Range | Count | Breakdown |
|---|---|---:|---|
| Original spec import | `USYD-1` .. `USYD-740` | `740` | `33` Epics + `101` Tasks + `606` Stories (**`707`** non-Epic tasks/stories + `33` Epics) |
| Post-import additions | `USYD-741` .. `USYD-815` | `75` | `41` Tasks + `34` Subtasks (breakdown below) |
| **Total live issues** | `USYD-1` .. `USYD-815` | **`815`** | `33` Epics, `142` Tasks, `606` Stories, `34` Subtasks |

### Post-import breakdown (`USYD-741..815`, 75 issues)
- `USYD-741..745` (`5`): QA, observability, contract parity, auth fuzzing, and data-integrity matrix (`USYD-T0701`, `T0703`–`T0706`).
- `USYD-746..755` (`10`): Mobile SDK/tooling/UX foundations & app-status/maintenance tasks.
- `USYD-756..786` (`31`): Dec 5 approved educational chat & subscription scope — core range `USYD-756..784` (`29`), plus safeguarding policy `USYD-785` and Flutter chat live integration `USYD-786`.
- `USYD-787..808` (`22`): Paper visual identity (`USYD-787..794`, `8`) and Fiqh consultation (`USYD-795..808`, `14`).
- `USYD-809..813` (`5`): Pre-launch specialist/owner release gates (legal, academic/Quran license, LiveKit/video DPA, commercial/pricing, support/safeguarding).
- `USYD-814` (`1`): Launch blocker — first-party staging Web/API ingress and host-only session boundary.
- `USYD-815` (`1`): Jira Cloud REST API integration verification Task (`Done`).

### Live Status & Scope Totals (2026-12-27)

| Metric | Count | Notes |
|---|---:|---|
| **Done** | **`98`** | Includes `13/18` Highest-priority tasks and `USYD-815` integration test |
| **Unresolved (`!= Done`)** | **`717`** | `815 - 98 = 717` = **`33` Epics + `684` non-Epics** |
| — `To Do` | `661` | Includes the `33` Epics and `5` owner/external gates `USYD-809..813` |
| — `In Progress` | `44` | Part of the `56` active issues |
| — `In Review` | `12` | Part of the `56` active issues |
| **Active (`In Progress` + `In Review`)** | **`56`** | `44` In Progress + `12` In Review |
| **Flutter read-only (unresolved)** | **`50`** | Exact `flutter` label (plus `1` Epic `USYD-4` labeled `usyd-e-flutter` = `51`) |
| **`launch-dec2026-critical` label** | **`30`** | `5` In Review, `15` In Progress, `10` To Do |
| **Highest priority (unresolved)** | **`5`** | Out of `18` total Highest (`13` Done) |

> **Why `707` and `717` both appear in historical reports:**  
> `707` is the count of **original non-Epic backlog items** (`USYD-T0001..T0707`, matching `automation/preflight.py` `"backlog_items": 707`).  
> `717` is the current live count of **all unresolved Jira issues** (`815 total - 98 Done = 717`, comprising `33` Epics + `684` non-Epics including post-import items).

---

## 2. The 5 Unresolved `Highest`-Priority Issues

| Key | Status | Launch-Critical | Summary |
|---|---|---|---|
| `USYD-71` | `In Review` | Yes | `[USYD-T0032]` Storage privacy and signed links |
| `USYD-77` | `In Review` | Yes | `[USYD-T0034]` Staging deploy & reversible migration protocol |
| `USYD-78` | `In Review` | No | `[USYD-T0035]` Documentation, operational bootstrap & ADRs |
| `USYD-80` | `In Review` | Yes | `[USYD-T0037]` Cross-repo compatibility and published contracts |
| `USYD-814` | `In Progress` | Yes | Launch blocker: first-party staging Web/API ingress and host-only session boundary |

---

## 3. Dec 29 2026 RC Target & MVP Go/No-Go Boundary

**Target RC freeze:** `2026-12-29 23:59 Africa/Cairo`

### In-scope for conditional adult-only limited pilot / closed preview RC
1. Core platform foundation (already `Done` for 13/18 Highest items) + security patches (`usayd-api` `ddf33a1`).
2. Same-origin / first-party staging ingress & host-only cookie/CSRF session boundary (`USYD-814`, `USYD-112`, `USYD-528`).
3. Published contract parity & consumer intake (`USYD-80`, `USYD-743`, OpenAPI v0.3.0 baseline + approved additive contracts).
4. Core adult learner/teacher vertical slice: public catalogue & pricing preview (`USYD-87/89/514/515/516`), scoped availability/booking (`USYD-92/357/358/415/537/538`), lesson report (`USYD-362/363/541/574`), and subscription read/quote review (`USYD-99/366/411/564/632`).
5. Storage privacy, staging deploy/rollback protocol, and operational runbooks (`USYD-71`, `USYD-77`, `USYD-78`, `USYD-64`).

### Explicitly OUT of scope / No-Go without separate sign-off
- Live paid checkout activation, real merchant charging, and production refund execution (gated by `USYD-812` & `USYD-99`).
- Minors / guardian accounts / kids mode live activation (gated by `USYD-809` & safeguarding `USYD-785`).
- LiveKit production video rooms or recording (gated by `USYD-811`).
- Unlicensed Quran text/audio publication, competitions, tagline, or badges (gated by `USYD-810`).
- Full educational chat Socket.IO production rollout, Fiqh consultation API, AI features, and GCC expansion.
- Any automated change to `usayd-flutter` (mobile owner holds sole write ownership).

### Go/No-Go Authority
- **Engineering can clear:** code defects, PR recovery, test isolation, CI/security checks, documentation, contract artifacts, staging smoke scripts.
- **Only the Owner / Specialists can clear:** `USYD-809..813`, `USYD-65`, real AWS/Cloudflare edge rules, staging deployment execution, and final Go/No-Go authorization.
