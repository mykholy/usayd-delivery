# Usayd Academy — Production-Readiness Launch Checklist

**Target RC freeze:** `2026-12-29 23:59 Africa/Cairo`  
**Release mode:** Conditional adult-only limited pilot / closed preview (no minors, no live paid checkout, no LiveKit recording unless explicitly cleared below).  
**Last updated:** `2026-12-27`

---

## 1. Backend (`mykholy/usayd-api`)
- [x] Core security patches merged (`ddf33a1`, `0b476b8`, PHP 8.4.28 verified).
- [x] Real HTTP session & account isolation test merged (`#75`).
- [x] OpenAPI `v0.3.0` (`19` operations) published and byte-verified against `usayd-web`.
- [x] Redis + Outbox test suite passing (`21/21`).
- [ ] Default `QUEUE_CONNECTION=sync` test suite `200/200` (PR `#82` in progress for `TransactionalOutboxTest.php:170`).
- [ ] Non-replayable cookie response idempotency guard merged (PR `#73` ready).
- [ ] Approved Wave 2 contract & runtime endpoints merged with MySQL 8.4 transactional + negative policy tests (`USYD-87/89/92/99`, `#52/#55/#58/#62–66/#70/#74/#77`).
- [ ] Signed durable OpenAPI release artifact published (`USYD-80`).

## 2. Frontend (`mykholy/usayd-web`)
- [x] Next.js production build & unit suite passing (`59/59`).
- [x] Prelaunch marketing/SEO pages, program detail UI, schedule/booking/report presentation slices merged (`b0d4794`).
- [x] Closed staging login preview smoke passed (`#36`).
- [ ] Browser cookie session & CSRF transport merged after security review (PR `#11` / `USYD-112`).
- [ ] First-party staging session ingress merged & deployed (PR `#38` / `USYD-814`).
- [ ] Interactive login screen retargeted to `main` & merged (PR `#35` / `USYD-528`).
- [ ] Localized checkout quote review panel merged (PR `#34` / `USYD-632`).
- [ ] Live catalogue APIs wired with zero fabricated content (pending Wave 2 API + `USYD-65`).

## 3. Security & Privacy
- [x] Secret scanning & SBOM workflow active (`USYD-79` Done).
- [x] Zero hardcoded credentials in `usayd-delivery`, `env-setup.sh`, and `ops/`.
- [ ] AWS S3 cross-prefix deny IAM policy, bucket public-access block, scanner freshness & retention sign-off (`USYD-71`).
- [ ] Rotation of any previously disclosed staging credentials confirmed by operator.
- [ ] First-party host-only cookie attributes (`HttpOnly`, `Secure`, `SameSite=Lax`, CSRF header) verified on live staging (`USYD-814`).
- [ ] Legal identity, eligible markets, minors block, and privacy consent notice signed (`USYD-809`).

## 4. Accessibility (`WCAG 2.1 AA`)
- [x] Automated `axe` + Playwright harness merged (`USYD-114` Done; 16 combinations per project).
- [ ] Full keyboard navigation, focus restoration & screen-reader pass on authenticated login, booking, and report flows once wired.
- [ ] Color contrast verified in light/dark themes on all newly integrated Wave 2 views.

## 5. Bilingual AR/EN & RTL/LTR
- [x] AR (`dir="rtl"`) and EN (`dir="ltr"`) public layout shells and RFC 7807 error localization implemented.
- [x] Regional `GET/PATCH /api/v1/me/preferences` roundtrip verified (locale/timezone).
- [ ] Zero untranslated keys or mixed-direction formatting defects across Wave 2 booking, report, and quote flows.
- [ ] `Accept-Language` and `Content-Language` headers verified end-to-end on live staging in both AR and EN.

## 6. Backup, Restore & Rollback
- [x] Reversible migration protocol and read-only storage verification commands exist (`USYD-77`).
- [ ] Isolated MySQL backup & restore drill executed with recorded RPO/RTO timings.
- [ ] Application rollback rehearsal (previous SHA + migration compatibility) executed and documented.
- [ ] Durable cross-VM execution lock (`refs/heads/ops/execution-lock`) smoke-tested (`d3f6ce43515b3fa18b4d504e6dcf47b1b206f97e`).

## 7. Staging Smoke Verification
- [x] Historical staging health HTTP 200 and `curl` 10-check contract PASS recorded (`2026-12-07`, SHA `0927a2ff`).
- [ ] Staging updated to current `main` with deployed revision identity exposed/verified (`USYD-64`, `USYD-77`, `USYD-119`).
- [ ] Cloudflare edge rule event explaining `urllib` HTTP 403 (`Ray a6645f437c631e37-AMS`) diagnosed without bypassing WAF.
- [ ] Authenticated browser login → refresh → logout → protected route E2E verified on live staging (`USYD-814`).

## 8. Owner Go / No-Go Sign-Off
- [ ] `USYD-809` Legal / markets / minors / privacy gate approved.
- [ ] `USYD-810` Academic / Quran license / brand tagline / badges gate approved.
- [ ] `USYD-811` LiveKit vendor / DPA / PoC gate approved (or video remains disabled).
- [ ] `USYD-812` Commercial / pricing / refund / merchant gate approved (or paid checkout remains disabled).
- [ ] `USYD-813` Support staffing & safeguarding policy gate approved.
- [ ] `USYD-65` Authentic content & media slots approved (40 slots / 11 screens).
- [ ] Explicit written Owner authorization to promote RC / deploy production.
