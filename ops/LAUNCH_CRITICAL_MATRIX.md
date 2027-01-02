# Usayd Academy — Launch-Critical Dependency Matrix (`30` Issues)

**Updated:** `2026-12-28` (post-Swarm merge completion)  
**Scope:** All **`30`** Jira issues carrying label `launch-dec2026-critical` (`6` transitioned to `Done` in Phase H; `24` remain unresolved, backed by merged core Swarm PRs #100–#112 and #49–#55).

| Key | Summary | Before → Current Status | Classification (Pre-Transition) | Merged PRs | Dependencies | Exact Remaining Work |
|---|---|---|---|---|---|---|
| `USYD-64` | [USYD-T0702] Release coordination across API-Web-Flutter | `In Review` | Implemented but requires verification | API #71/#87, Web #38/#39/#40, Delivery #34/#35 | USYD-77, USYD-80, USYD-809..813 | Cross-repo release sign-off, deployed staging revision identity, owner Go/No-Go |
| `USYD-65` | [USYD-T0707] Approve owner content slots and authentic media | `In Progress` | Owner or external approval required | — | Owner content delivery | Approve 40 authentic media/content slots across 11 public screens |
| `USYD-71` | [USYD-T0032] Storage privacy and signed links | `In Review` | Implemented but requires verification | API storage/ClamAV PRs (ClamAV 1.5.5 PASS) | AWS IAM/S3 provisioning | Cross-prefix deny policy proof, bucket public-access block, RealS3 CI bucket, retention/DPO sign-off |
| `USYD-77` | [USYD-T0034] Staging deploy & reversible migration protocol | `In Review` | Implemented but requires verification | API #75, #82, #86, #87 (22/22 reversible migrations) | Staging Forge/Cloudflare access | Verify deployed SHA matching main, diagnose Cloudflare urllib 403, live staging backup/restore & rollback drill |
| `USYD-80` | [USYD-T0037] Cross-repo compatibility and published contracts | `In Review` | Implemented but requires verification | API #42, #71, #84, #87 (OpenAPI 0.5.0) | USYD-743 | Publish signed OpenAPI 0.5.0 artifact & re-pin consumer SDK inside usayd-web |
| `USYD-84` | [USYD-T0038] IAM: approve scope, OpenAPI and state-machine contract | `In Progress` | Partially implemented | API #74 (IAM_REVIEW.md) | USYD-809 | Formal IAM scope/state-machine sign-off (guardian/minor & OTP flows still pending) |
| `USYD-87` | [USYD-T0041] GEO: approve scope, OpenAPI and state-machine contract | `In Progress` | Partially implemented | API #52 (GEO_REVIEW.md), #84 | USYD-809 | Formal GEO market eligibility approval & state-machine sign-off |
| `USYD-88` | [USYD-T0042] PROF: approve scope, OpenAPI and state-machine contract | `To Do` | Blocked by dependency | — | USYD-84, USYD-809 | Draft & approve PROF profile scope, OpenAPI and state-machine contract |
| `USYD-89` | [USYD-T0043] CURR: approve scope, OpenAPI and state-machine contract | `In Progress` | Partially implemented | API #55 (CURR_REVIEW.md), #84 | USYD-810 | Formal CURR catalogue/curriculum contract sign-off & academic license alignment |
| `USYD-90` | [USYD-T0044] TCHR: approve scope, OpenAPI and state-machine contract | `In Progress` | Partially implemented | API #77 (TCHR_REVIEW.md) | USYD-809, USYD-810 | Formal TCHR onboarding/publication contract approval |
| `USYD-92` | [USYD-T0046] BOOK: approve scope, OpenAPI and state-machine contract | `In Progress` | Partially implemented | API #63, #65, #70, #86, #87 | USYD-809, USYD-812 | Approve full BOOK lifecycle (cancel/reschedule/makeup/holds beyond MVP reserve) |
| `USYD-99` | [USYD-T0053] PAY: approve scope, OpenAPI and state-machine contract | `In Progress` | Partially implemented | API #61, #62, #86, #87 | USYD-812 | Approve full PAY contract (gateway, webhooks, renewals, refunds; checkout_enabled stays false) |
| `USYD-112` | [USYD-T0067] Web authenticated HTTP and typed OpenAPI SDK | `In Review` | Implemented but requires verification | Web #11 (cookie/CSRF), #39 (typed MVP client) | USYD-80, USYD-814 | Live staging HTTPS host-only cookie/CSRF verification + OpenAPI 0.5.0 re-pin |
| `USYD-119` | [USYD-T0074] Web release pipeline & staging preview | `In Progress` | Implemented but requires verification | Web #36, #38, #39, #40 | USYD-77, USYD-814 | Live staging preview deploy verification with expected SHA + closed preview checks |
| `USYD-337` | [USYD-T0302] API POST /api/v1/auth/login (post__auth_login) | `In Progress` → **`Done`** | Implemented and verified | API #9, #16, #19, #42 | None (staging cookie under USYD-814) | None — transitioned to Done in Phase H |
| `USYD-338` | [USYD-T0303] API POST /api/v1/auth/refresh (post__auth_refresh) | `In Progress` → **`Done`** | Implemented and verified | API #9, #16, #19, #42, #73 | None | None — transitioned to Done in Phase H |
| `USYD-344` | [USYD-T0309] API GET /api/v1/programs (get__programs) | `To Do` → **`Done`** | Implemented and verified | API #84, #85 | None | None — transitioned to Done in Phase H |
| `USYD-345` | [USYD-T0310] API GET /api/v1/programs/{programId} (get__programs__programId) | `To Do` → **`Done`** | Implemented and verified | API #84, #85 | None | None — transitioned to Done in Phase H |
| `USYD-406` | [USYD-T0371] API GET /api/v1/public/markets (get__api_v1_public_markets) | `To Do` → **`Done`** | Implemented and verified | API #84, #85 | None | None — transitioned to Done in Phase H |
| `USYD-407` | [USYD-T0372] API GET /api/v1/public/pricing (get__api_v1_public_pricing) | `To Do` → **`Done`** | Implemented and verified | API #84, #85 | None | None — transitioned to Done in Phase H |
| `USYD-514` | [USYD-T0479] UX-PUBLIC-001: Marketing Home — Next.js production screen | `In Progress` | Implemented but requires verification | Web #21 (home visual) | USYD-65, USYD-810 | Final authentic media/tagline + live staging catalogue verification |
| `USYD-515` | [USYD-T0480] UX-PUBLIC-002: Programs Directory — Next.js production screen | `In Progress` | Implemented but requires verification | Web programs route (#39/#40) | USYD-65, USYD-344 (Done) | Live staging API-backed catalogue verification + authentic media |
| `USYD-516` | [USYD-T0481] UX-PUBLIC-003: Program Detail — Next.js production screen | `In Progress` | Implemented but requires verification | Web program detail route (#39/#40) | USYD-65, USYD-345 (Done) | Live staging API-backed detail verification + authentic media |
| `USYD-528` | [USYD-T0493] UX-AUTH-003: Login — Next.js production screen | `In Progress` | Implemented but requires verification | Web #23, #35, #36 | USYD-112, USYD-814 | Live staging HTTPS interactive browser login/refresh/logout verification |
| `USYD-809` | Pre-launch gate: legal identity, eligible markets, minors and privacy consent | `To Do` | Owner or external approval required | — | External Legal / Owner | Legal entity, launch markets, minors/guardian consent, privacy notice & DPO review |
| `USYD-810` | Pre-launch gate: Quran licence, competition terms, age modes, tagline and badge catalogue | `To Do` | Owner or external approval required | — | External Academic / Owner | Licensed Quran text/recitation rights, competition terms, age modes, official tagline & badges |
| `USYD-811` | Pre-launch gate: LiveKit vendor and region/DPA/PoC acceptance | `To Do` | Owner or external approval required | — | External Vendor / Owner | LiveKit vendor selection, region hosting, signed DPA, PoC latency/stability acceptance |
| `USYD-812` | Pre-launch gate: commercial price books, renewal/refunds and payroll terms | `To Do` | Owner or external approval required | — | External Commercial / Owner | Approved price books, merchant profile, tax/FX, renewal/refund & teacher payroll terms |
| `USYD-813` | Pre-launch gate: support staffing and break-glass safeguarding policy | `To Do` | Owner or external approval required | — | External Operations / Owner | Support staffing schedule, escalation SLAs & break-glass safeguarding policy |
| `USYD-814` | Launch blocker: first-party staging Web/API ingress and host-only session boundary | `In Progress` | Implemented but requires verification | Web #38 (`4879863`) | Forge/Cloudflare operator config | Apply `SESSION_DOMAIN=null` + first-party staging hostname/proxy routing & verify host-only cookies |

## Summary Counts (`launch-dec2026-critical`)
- **Total tracked:** `30`
- **Transitioned to `Done` in Phase H:** `6` (`USYD-337`, `USYD-338`, `USYD-344`, `USYD-345`, `USYD-406`, `USYD-407`)
- **Still unresolved:** `24` (`In Review`: `5`, `In Progress`: `13`, `To Do`: `6`)

---

## Post-Phase 4 Remaining Critical Tickets (24) (2026-12-27T16:00Z)

All 6 closed critical API implementation items are resolved. The remaining **`24`** `launch-dec2026-critical` unresolved tickets are owner gates, contract approvals, or staging/infra evidence:
- **Owner gates (`6`):** `USYD-809`, `USYD-810`, `USYD-811`, `USYD-812`, `USYD-813`, `USYD-65`
- **Highest infra/staging blockers (`4` labeled; `USYD-78` is 5th Highest without label):** `USYD-71`, `USYD-77`, `USYD-80`, `USYD-814`
- **Contract sign-offs (`7`):** `USYD-84` (IAM), `USYD-87` (GEO), `USYD-88` (PROF), `USYD-89` (CURR), `USYD-90` (TCHR), `USYD-92` (BOOK), `USYD-99` (PAY)
- **Release/staging Web verification (`7`):** `USYD-64`, `USYD-112`, `USYD-119`, `USYD-514`, `USYD-515`, `USYD-516`, `USYD-528` (exact sum: `6 + 4 + 7 + 7 = 24`).

---

## Final Checkpoint Confirmation (2026-12-27T16:28Z)

- Live query confirmed **`30`** `launch-dec2026-critical` issues (`6` `Done`, **`24` unresolved**: `5` `In Review`, `13` `In Progress`, `6` `To Do`).
- **Evidence attached without premature closure:**
  - `USYD-71` (`In Review`): `s3_private` config verified (`AWS_PRIVATE_BUCKET` + `AWS_PRIVATE_PREFIX`), listing-only PASS; `--object-roundtrip`, key rotation, and bucket-level policies remain.
  - `USYD-77` (`In Review`): PR `#96` scheduler merged & live (`a863e26`), `26/26` migrations Ran, pilot catalog seeded; Forge cron/queue/staging backup drill remain.
  - `USYD-80` (`In Review`): PR `#97` OpenAPI `0.11.0` (`61` ops, SHA256 `2bf0b125...`) published.
  - `USYD-814` (`In Progress`): Web PR `#44` first-party proxy live on staging (`67a2559`); `NEXT_PUBLIC_API_BASE_URL` + `SESSION_DOMAIN=null` cutover & browser login remain.
  - `USYD-64` (`In Review`): updated release checkpoint recorded.
- **Additional non-labeled issues transitioned to `Done`:** `USYD-348`, `USYD-482` (both linked to API PR `#97`).

---

## Dec 28 Live Staging Proof Addendum (`2026-12-28T00:46Z`)

- **`USYD-814`:** Transitioned **`In Progress → In Review`** after live Chromium staging auth E2E **PASS** (host-only cookies, CSRF rotation, `register 201`, `login 200`, `me 200`, reload `200`, cross-role admin `403/403`, `logout 200` → `401`, `0` 5xx).
- **`USYD-71`:** Owner ran `usayd:verify-staging-storage --object-roundtrip` → **PASS** (remains `In Review` for bucket policy/retention/rotation).
- **`USYD-77`:** Confirmed `schedule:list` (3 tasks), outbox `847.19 ms`, Redis `7.4.2`, Supervisor `worker-1278621` RUNNING (`0` failed jobs); remains `In Review` for persistent cron + DB restore drill.
- **`USYD-515` & `USYD-528`:** Live staging screenshots/checks posted (remain `In Progress` pending `USYD-65`/`810`/`812` and closed-login activation).
- **Updated launch-critical status distribution (`24` unresolved):** `6` `In Review`, `12` `In Progress`, `6` `To Do`. See [DEC30_RELEASE_EXECUTION_MATRIX.md](DEC30_RELEASE_EXECUTION_MATRIX.md).

---

## Final Release Candidate Addendum (`2027-01-02T03:37Z`)

- **Live paginated Jira (`9` pages):** `815` total | **`152` Done (+5)** | `624` To Do | `23` In Progress | **`16` In Review (-5)** | **`663` unresolved** | **`30` `launch-dec2026-critical` (`6` Done, `24` unresolved — unchanged)**.
- **Transitioned to `Done` (`5` verified non-Flutter Admin tickets):** `USYD-586`, `USYD-592`, `USYD-596`, `USYD-600`, `USYD-604`.
- **Evidence comments added (status preserved pending formal sign-off / external gates):** `USYD-64`, `USYD-90`, `USYD-528`, `USYD-757`.
- **Zero Flutter tickets touched; zero owner/legal/commercial/safeguarding/LiveKit external gates closed.**


