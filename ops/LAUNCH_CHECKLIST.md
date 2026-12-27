# Usayd Academy — Production-Readiness Launch Checklist

**Target RC freeze:** `2026-12-29 23:59 Africa/Cairo`  
**Release mode:** Conditional adult-only limited pilot / closed preview (`checkout_enabled: false`, no minors, no LiveKit recording unless explicitly cleared below).  
**Last updated:** `2026-12-27` (post-Phase F verification)

---

## 1. Backend (`mykholy/usayd-api` @ `7e2d5f1`)
- [x] Core security patches merged (`ddf33a1`, `0b476b8`, `11eef7d` Carbon/Predis; PHP 8.4.28 verified).
- [x] Real HTTP session & account isolation test merged (`#75`).
- [x] Non-replayable cookie response idempotency guard merged (`#73`).
- [x] Outbox queue driver isolation merged (`#82`).
- [x] All `22` MySQL 8.4 migrations reversible (`migrate:fresh` → `migrate:reset` → `migrate` PASS).
- [x] Full PHPUnit suite passing with MySQL + Redis + ClamAV 1.5.5 (`292 passed, 1 skipped [RealS3], 0 failed`, `2,830` assertions).
- [x] Pint (`288` files), architecture boundaries (`6/6`), DB foundations, concurrency harness, queue lifecycle, and OpenAPI lint (`13/13`) PASS.
- [x] OpenAPI `0.5.0` (`27` paths, `31` operations) matches all production routes.
- [ ] Dependabot PRs `#79–81` reviewed/merged (non-blocking maintenance).
- [ ] Signed durable OpenAPI `0.5.0` release artifact published & re-pinned in `usayd-web` (`USYD-80`).

## 2. Frontend (`mykholy/usayd-web` @ `5d0fced`)
- [x] `pnpm lint && pnpm typecheck && pnpm test && pnpm build` PASS (`90/90` unit tests, Next.js `16.4.6` Turbopack build clean).
- [x] CI Playwright E2E green (`212/212` passed, run `52094722089`).
- [x] Browser cookie session & CSRF transport merged (`#11` / `USYD-112`).
- [x] First-party staging session ingress candidate merged (`#38` / `USYD-814`).
- [x] Interactive login screen merged (`#35` / `USYD-528`).
- [x] Localized checkout quote review panel merged (`#34` / `USYD-632`).
- [x] Learner portal (`#39`) and teacher/admin portal (`#40`) merged; all 8 SSR routes return `200` + `noindex`.
- [ ] Live staging catalogue/portal integration verified against deployed staging API (`USYD-64/814`).
- [ ] Approved authentic media populated (`USYD-65`).

## 3. Integrated Full-Stack E2E (Phase F Local Smoke)
- [x] WF1 Health & Public Catalogue AR/EN + RFC 7807 `404` (`application/problem+json`).
- [x] WF2 4-role auth login, `/me` `200`, unauthenticated `401`, learner admin denial `403`.
- [x] WF3 Available slots, atomic booking `201`, idempotent replay `201` (same ID), learner B conflict `409`, isolation `A=1, B=0`.
- [x] WF4 Join window inside window `200` (`can_join: true`), cross-learner denial `403`.
- [x] WF5 Report draft `201`, draft hidden from learner `404`, publish `200`, published visible `200`.
- [x] WF6 Own-only subscriptions `200` (`A=1, B=0`), quote arithmetic `200` (`checkout_enabled: false`, exact integer minor units).
- [x] WF7 Admin feature flags `200`, queue metrics `200`, missing audit reason `403`, update + restore `200` with `2` `AuditEvent` rows.
- [x] WF8 All 8 Web SSR routes return `200` with `noindex`.

## 4. Security, Privacy & Recovery
- [x] Secret scanning & SBOM workflow active (`USYD-79` Done); zero credentials/emails in `ops/`.
- [x] ClamAV 1.5.5 real-engine signature detection verified locally (`ClamAvScannerTest` PASS).
- [x] Durable cross-VM execution lock (`refs/heads/ops/execution-lock`) actively used and smoke-tested.
- [ ] AWS S3 cross-prefix deny IAM policy, bucket public-access block, `RealS3IntegrationTest` CI bucket, scanner freshness & retention sign-off (`USYD-71`).
- [ ] Rotation of any previously disclosed staging credentials confirmed by operator.
- [ ] Isolated MySQL/S3 backup & restore drill + app rollback rehearsal executed on staging (`USYD-77`).

## 5. Staging Deployment & Edge Verification (Operator Only)
- [ ] Real staging deployed to `usayd-api` `7e2d5f1` & `usayd-web` `5d0fced` with revision identity exposed (`USYD-64`, `USYD-77`, `USYD-119`).
- [ ] Cloudflare edge rule event explaining `urllib` HTTP 403 (`Ray a6645f437c631e37-AMS`) diagnosed without bypassing WAF.
- [ ] Authenticated browser login → refresh → logout → protected route E2E verified over HTTPS on live staging (`USYD-814`).

## 6. Owner Go / No-Go Sign-Off (Required Before Production)
- [ ] `USYD-809` Legal / markets / minors / privacy gate approved.
- [ ] `USYD-810` Academic / Quran license / brand tagline / badges gate approved.
- [ ] `USYD-811` LiveKit vendor / DPA / PoC gate approved (or video remains disabled).
- [ ] `USYD-812` Commercial / pricing / refund / merchant gate approved (`checkout_enabled` stays `false`).
- [ ] `USYD-813` Support staffing & safeguarding policy gate approved.
- [ ] `USYD-65` Authentic content & media slots approved (40 slots / 11 screens).
- [ ] Explicit written Owner authorization to promote RC / deploy production.

---

## Release Readiness Gate Summary (2026-12-27T16:00Z)

- [x] API MVP backend (`0.10.0`, 59 ops) merged & auto-deployed on staging (`f65338e4e12fabffc17c94c0f875136d04e7a5f7`)
- [x] Web student, teacher & admin journeys merged & auto-deployed on staging (`2ae0d7ba7777b09f349a4540cfcf4d53ff9339b9`)
- [x] Live staging revision headers verified (`verify-staging.mjs` **8/8 PASS**)
- [x] 15/15 real E2E acceptance suite passed (local MySQL + Redis + sandbox + LiveKit JWT)
- [x] Local MySQL backup/restore rehearsal passed (`28/28` tables, `2/2` triggers)
- [x] Real paid charging, minors, recording (`roomRecord: false`), and AI flags kept **OFF**
- [ ] Forge staging `SESSION_DOMAIN=null` & first-party ingress (`USYD-814`)
- [ ] Forge staging `php artisan usayd:seed-pilot-catalog`
- [ ] Staging DB backup/restore drill & S3 IAM evidence (`USYD-71`, `USYD-77`)
- [ ] Owner approvals (`USYD-809..813`, `USYD-65`, `USYD-93`)
- **Production Verdict:** **NO-GO** until unchecked staging & owner gates are completed.
