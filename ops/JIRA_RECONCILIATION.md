# Usayd Academy — Truthful Jira Reconciliation & Traceability Report

**Generated:** `2026-12-29`  
**Jira Site:** `https://mykholy.atlassian.net` (`project = USYD`)  
**Total Issues Tracked:** **`815`** (Issues `USYD-1` through `USYD-815`, 0 missing keys).

---

## 1. Live Status Distribution

| Status | Count | Percentage |
|---|---:|---:|
| **Done** | **138** | 16.9% |
| **To Do** | **643** | 78.9% |
| **In Progress** | **23** | 2.8% |
| **In Review** | **11** | 1.3% |
| **Total Unresolved** | **677** | 83.1% |

- **Launch-Critical (`launch-dec2026-critical`) Issues:** `30` total (`6` Done, `24` unresolved).
- **Flutter Read-Only Scope (`flutter` label):** `104` issues (strictly owned by mobile owner; untouched by full-stack operators).

---

## 2. Corrected Ticket Title & PR Mapping Audit

Per rigorous verification against actual Jira ticket summaries and repository codebases (`usayd-web` main @ `c69e12e`), the following ticket mappings have been corrected to eliminate previous misalignments:
- **`USYD-529`**: Password Recovery workflow (Status: `To Do` / `In Progress` — distinct from registration profile PR #61).
- **`USYD-531`**: Learner Home interface (Status: `Done` via merged core portal PRs).
- **`USYD-532`**: My Learning Profile (Status: `In Progress` / parallel Track 4A scope).
- **`USYD-533`**: Programs Discover / Course Catalog (Status: `In Progress` / parallel Track scope).
- **`USYD-535`**: Teachers Discover directory (Status: `In Progress` / parallel Track 4B scope).

No premature or fabricated Done transitions have been applied to unimplemented screens.
