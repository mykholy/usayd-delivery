# Usayd Academy — Blockers & Release Gates

**Updated:** `2026-12-27`  
This register strictly separates **engineering-solvable blockers** from **owner-only / external gates** so engineers never fabricate legal, academic, vendor, or deployment sign-offs.

---

## 1. Engineering-Solvable Blockers (Active in Wave 1 / Wave 2)

| Blocker | Repo / Jira | Current Status | Resolution Path |
|---|---|---|---|
| Default `sync` queue test failure (`TransactionalOutboxTest.php:170`) | `usayd-api` | **In progress (PR `#82`)** | Isolate queue driver in `test_artisan_outbox_worker_command_executes_successfully` so default `QUEUE_CONNECTION=sync` suite passes `200/200`; resolve `dependency-security` failure observed on `#82` head. |
| Non-replayable cookie response idempotency risk | `usayd-api` / `USYD-T0025` | **Ready (PR `#73`)** | Reject cookie-setting responses from idempotency replay store atomically; all checks green, ready for review/merge. |
| Stacked Web login PR `#35` failing `human-approval-gate` | `usayd-web` / `USYD-528` | **Queued behind `#11`** | Gate fails because base is `feat/USYD-T0067-browser-session-client`, not `main`. Merge `#11` after security approval, then retarget `#35` to `main`. |
| First-party staging Web/API ingress code readiness | `usayd-web` / `USYD-814` | **Draft ready (PR `#38`)** | Fail-closed staging session ingress candidate is green in CI; requires review + live staging cutover by operator. |
| OpenAPI contract gaps for Wave 2 endpoints (`GEO`/`CURR`/`BOOK`/`PAY`/`TCHR`/`IAM`) | `usayd-api` / `USYD-80,84,87,89,90,92,99` | **Candidates open (`#52,#55,#58,#74,#77`)** | Technical review & reconciliation against `v0.3.0`; owner/specialist approval needed before activating production-facing endpoints. |
| Application ports without DB adapters/routes | `usayd-api` / `USYD-357,358,362,363,366,415` | **Drafts open (`#62–66,#70`)** | Wire Eloquent/MySQL 8.4 adapters, thin controllers, RFC 7807 errors, negative policy tests, and OpenAPI updates in Wave 2. |

---

## 2. Genuine Owner-Only & External Release Gates (Cannot Be Closed by Engineering)

| Key | Priority | Status | Gate Domain | Required External / Owner Evidence |
|---|---|---|---|---|
| `USYD-809` | High | `To Do` | **Legal / Markets / Minors / Privacy** | Legal entity identity, eligible launch countries, minors/guardian consent policy, privacy notice & DPO review. |
| `USYD-810` | High | `To Do` | **Academic / Quran License** | Licensed Quran text/recitation source rights, competition terms, age modes, official tagline & badge catalogue approval. |
| `USYD-811` | High | `To Do` | **Video Vendor / DPA (LiveKit)** | LiveKit vendor selection, region hosting, signed DPA, PoC latency/stability acceptance. |
| `USYD-812` | High | `To Do` | **Commercial / Pricing / Merchant** | Approved price books, merchant profile, tax/FX, renewal/refund policy, and teacher payroll terms. |
| `USYD-813` | High | `To Do` | **Operations / Safeguarding** | Support staffing schedule, escalation SLAs, and break-glass safeguarding policy (`USYD-785` coordination). |
| `USYD-65` | High | `In Progress` | **Owner Content & Authentic Media** | Approval and authentic assets for 40 content slots across 11 public screens (`management/` slot inventory). |
| `USYD-64` | High | `In Review` | **Release Coordination** | Cross-repo release sign-off, deployed staging revision identity, and owner Go/No-Go decision. |
| `USYD-71` | Highest | `In Review` | **Storage Privacy / AWS IAM** | Cross-prefix deny policy proof, bucket public-access block, malware scanner freshness, legal retention policy, and credential rotation confirmation. |
| `USYD-77` | Highest | `In Review` | **Staging Deploy & Recovery** | Real deployed SHA matching `main`, isolated DB/S3 restore & rollback drill, and Cloudflare edge event analysis for `urllib` 403 (`Ray a6645f437c631e37-AMS`). |
| `USYD-814` | Highest | `In Progress` | **Staging Ingress & Edge Config** | Operator-applied first-party staging hostname/proxy routing & host-only session cookie verification on live staging. |

---

## 3. Scope Governance Notes
- **No fabricated approvals:** Do not transition `USYD-809..813`, `USYD-65`, `USYD-71`, or `USYD-77` to `Done` without verifiable external/owner evidence attached to Jira.
- **No Flutter modifications:** The `50` unresolved `flutter`-labeled issues belong to the mobile owner; read-only tracking only.
- **No secret commits or production deploys:** Deployment and secret rotation remain operator/owner-authorized actions.
