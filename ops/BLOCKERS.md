# Usayd Academy — Blockers & Release Gates

**Updated:** `2026-12-27` (post-Phase F verification)  
All Wave 1 and Wave 2 engineering blockers have been **cleared on `main`**. Only maintenance items and genuine external/owner-only production gates remain.

---

## 1. Cleared Engineering Blockers (`2026-12-27`)

| Former Blocker | Repo / Jira | Resolution |
|---|---|---|
| Default `sync` queue test failure (`TransactionalOutboxTest.php:170`) | `usayd-api` | **CLEARED** — PR `#82` (`949c1b1`); full MySQL + Redis + ClamAV suite now `292 passed, 1 skipped, 0 failed`. |
| Non-replayable cookie response idempotency risk | `usayd-api` / `USYD-T0025` | **CLEARED** — PR `#73` (`0baf7c2`). |
| Carbon / Predis security advisories | `usayd-api` | **CLEARED** — PR `#83` (`11eef7d`). |
| Stacked Web login PR `#35` base mismatch | `usayd-web` / `USYD-528` | **CLEARED** — PR `#11` (`77395dc`) & `#35` (`ed3559d`) merged to `main`. |
| First-party staging ingress code candidate | `usayd-web` / `USYD-814` | **CODE CLEARED** — PR `#38` (`4879863`) merged; live staging cutover remains in Section 2 below. |
| Wave 2 runtime API endpoints & DB adapters | `usayd-api` / `USYD-344,345,357,358,361,362,363,366,406,407,411,415` | **CLEARED** — PRs `#84–87` merged (`7e2d5f1`); OpenAPI `0.5.0` (`27` paths, `31` ops); Phase F E2E `36/36` PASS. |
| Wave 2 learner/teacher/admin portals & quote panel | `usayd-web` / `USYD-537–541,564,574,632` | **CLEARED** — PRs `#34`, `#39`, `#40` merged (`5d0fced`); `90` unit + `212` CI E2E + SSR `200` PASS. |

---

## 2. Minor Engineering Follow-Up (Non-Blocking for Internal RC)

| Item | Repo / Jira | Status | Next Action |
|---|---|---|---|
| Dependabot PRs `#79`, `#80`, `#81` | `usayd-api` | Open | Review & merge `laravel/framework`, `nunomaduro/collision`, `phpunit/phpunit` bumps in next maintenance batch. |
| OpenAPI `0.5.0` consumer re-pin & signed artifact | `usayd-api` / `usayd-web` / `USYD-80` | Open | Sync `usayd-api` `docs/api/implemented.openapi.json` (`0.5.0`) into `usayd-web` and publish signed artifact. |
| Isolated S3/MinIO CI runner for `RealS3IntegrationTest` | `usayd-api` / `USYD-71` | Open | Currently `1 skipped` locally; enable when isolated CI bucket credentials are configured. |

---

## 3. Genuine Owner-Only & External Release Gates (Cannot Be Closed by Engineering)

| Key | Priority | Status | Gate Domain | Required External / Owner Evidence |
|---|---|---|---|---|
| `USYD-809` | High | `To Do` | **Legal / Markets / Minors / Privacy** | Legal entity identity, eligible launch countries, minors/guardian consent policy, privacy notice & DPO review. |
| `USYD-810` | High | `To Do` | **Academic / Quran License** | Licensed Quran text/recitation source rights, competition terms, age modes, official tagline & badge catalogue approval. |
| `USYD-811` | High | `To Do` | **Video Vendor / DPA (LiveKit)** | LiveKit vendor selection, region hosting, signed DPA, PoC latency/stability acceptance. |
| `USYD-812` | High | `To Do` | **Commercial / Pricing / Merchant** | Approved price books, merchant profile, tax/FX, renewal/refund policy, and teacher payroll terms. |
| `USYD-813` | High | `To Do` | **Operations / Safeguarding** | Support staffing schedule, escalation SLAs, and break-glass safeguarding policy (`USYD-785` coordination). |
| `USYD-65` | High | `In Progress` | **Owner Content & Authentic Media** | Approval and authentic assets for 40 content slots across 11 public screens. |
| `USYD-64` | High | `In Review` | **Release Coordination** | Cross-repo release sign-off, deployed staging revision identity, and owner Go/No-Go decision. |
| `USYD-71` | Highest | `In Review` | **Storage Privacy / AWS IAM** | Cross-prefix deny policy proof, bucket public-access block, scanner freshness, legal retention policy, and credential rotation confirmation. |
| `USYD-77` | Highest | `In Review` | **Staging Deploy & Recovery** | Real deployed SHA matching `main`, isolated DB/S3 restore & rollback drill, and Cloudflare edge event analysis for `urllib` 403 (`Ray a6645f437c631e37-AMS`). |
| `USYD-814` | Highest | `In Progress` | **Staging Ingress & Edge Config** | Operator-applied first-party staging hostname/proxy routing & host-only session cookie verification on live staging. |

---

## 4. Scope Governance Notes
- **No fabricated approvals:** Do not transition `USYD-809..813`, `USYD-65`, `USYD-71`, `USYD-77`, or `USYD-814` to `Done` without verifiable external/owner evidence attached to Jira.
- **No Flutter modifications:** The `50` unresolved `flutter`-labeled issues belong to the mobile owner; read-only tracking only.
- **No secret commits or production deploys:** Deployment and secret rotation remain operator/owner-authorized actions.

---

## Remaining Release Blockers (Post-Recovery) (2026-12-27T16:00Z)

### Operator / Infrastructure Actions (Forge Staging)
1. Set `SESSION_DOMAIN=null` in Forge staging API env (currently emits `domain=.mavvix.com` on cookies) and mount first-party ingress (`USYD-814`).
2. Run `php artisan usayd:seed-pilot-catalog` on Forge staging API (currently returns empty markets/programs arrays).
3. Run staging DB backup & isolated restore drill per `ops/STAGING_DEPLOY_AND_ROLLBACK_RUNBOOK.md`.
4. Confirm S3/IAM cross-prefix deny, public-access block, and retention evidence (`USYD-71`).

### Owner Decisions Required (Cannot Be Closed by Engineering)
- `USYD-809` Legal identity, eligible markets, minors & privacy consent
- `USYD-810` Quran licence, competition terms, age modes, tagline & badge
- `USYD-811` LiveKit vendor, region/DPA & PoC acceptance (blocks `USYD-361` & `USYD-93`)
- `USYD-812` Commercial price books, renewal/refunds & payroll terms (keeps live charging OFF)
- `USYD-813` Support staffing & break-glass safeguarding policy
- `USYD-65` 40 authentic owner content slots & approved media
