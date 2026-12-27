# Usayd Academy — Execution Queue

**Snapshot date:** `2026-12-27` (post-Wave 2 merge & Phase F verification)  
**Source of truth:** Live Jira Cloud (`815` total, `717` unresolved) + live GitHub open PRs (`3` API Dependabot, `0` Web, `0` Delivery).  
**Allowed classifications (8 exact categories):** `Verified implemented`, `Partially implemented`, `P0 release blocker`, `P1 MVP enhancement`, `Post-MVP`, `Duplicate`, `Blocked`, `Epic or tracking container`.

---

## 1. Highest Priority Unresolved (5 Issues)

| Key | Status | Classification | Rationale / Current State |
|---|---|---|---|
| `USYD-814` | `In Progress` | `P0 release blocker` | First-party staging Web/API ingress & host-only session boundary. Web PR `#38` merged (`4879863`), closed-preview `noindex` SSR verified; **live staging ingress/Cloudflare cutover remains required**. |
| `USYD-71` | `In Review` | `Blocked` | Storage privacy & signed links. ClamAV 1.5.5 engine test PASS locally; `RealS3IntegrationTest` skipped without isolated S3/MinIO; waiting on external IAM/retention/DPO evidence. |
| `USYD-77` | `In Review` | `Blocked` | Staging deploy & reversible migration protocol. `22/22` reversible MySQL migrations verified locally; waiting on real staging SHA proof, restore/rollback drill, and Cloudflare `urllib` 403 root cause. |
| `USYD-80` | `In Review` | `Partially implemented` | Cross-repo compatibility & published contracts. OpenAPI `0.5.0` (`27` paths, `31` ops) verified on `usayd-api` `main`; signed release artifact & `usayd-web` pin update pending. |
| `USYD-78` | `In Review` | `Partially implemented` | Documentation, operational bootstrap & ADRs. Cross-VM lock & 8 `ops/*.md` docs complete; cross-team sign-off & named approvers pending. |

---

## 2. All 30 `launch-dec2026-critical` Issues

| # | Key | Status | Priority | Classification | Summary & Current Verified State |
|---:|---|---|---|---|---|
| 1 | `USYD-64` | `In Review` | High | `Epic or tracking container` | Release coordination across API–Web–Flutter (Phase F engineering checks PASS; awaits real staging + owner evidence) |
| 2 | `USYD-65` | `In Progress` | High | `Blocked` | Approve owner content slots & authentic media (40 slots / 11 screens; owner-supplied assets required) |
| 3 | `USYD-71` | `In Review` | Highest | `Blocked` | Storage privacy & signed links (external AWS IAM/S3/DPO evidence) |
| 4 | `USYD-77` | `In Review` | Highest | `Blocked` | Staging deploy & reversible migration protocol (staging SHA/rollback/Cloudflare evidence) |
| 5 | `USYD-80` | `In Review` | Highest | `Partially implemented` | Cross-repo compatibility & published contracts (`0.5.0` verified; signed artifact & Web re-pin open) |
| 6 | `USYD-84` | `In Progress` | High | `Partially implemented` | IAM contract reconciliation (API `#74` merged `0e0b641`; owner sign-off open) |
| 7 | `USYD-87` | `In Progress` | High | `Partially implemented` | GEO market/pricing contract candidate (API `#52` merged `01ba6c6`; owner sign-off open) |
| 8 | `USYD-88` | `To Do` | High | `P1 MVP enhancement` | PROF contract approval (scope, OpenAPI, state machine) |
| 9 | `USYD-89` | `In Progress` | High | `Partially implemented` | CURR public catalogue contract candidate (API `#55` merged `c941d6f`; owner sign-off open) |
| 10 | `USYD-90` | `In Progress` | High | `Partially implemented` | TCHR publication policy candidate (API `#77` merged `223fdd5`; sign-off open) |
| 11 | `USYD-92` | `In Progress` | High | `Partially implemented` | BOOK contract approval (runtime wired in API `#86`/`#87`, Phase F E2E PASS; formal approval open) |
| 12 | `USYD-99` | `In Progress` | High | `Partially implemented` | PAY subscription lifecycle candidate (API `#58` merged `0d3b83c`; live checkout disabled pending `USYD-812`) |
| 13 | `USYD-112` | `In Review` | High | `Verified implemented` | Web browser cookie session & CSRF transport (Web `#11` merged `77395dc`; live staging verification tracked under `USYD-814`) |
| 14 | `USYD-119` | `In Progress` | High | `Partially implemented` | Web release pipeline & staging preview (CI `90` unit + `212` E2E PASS; live staging revision open) |
| 15 | `USYD-337` | `In Progress` | High | `Partially implemented` | `POST /api/v1/auth/login` (4-role login verified HTTP `200` in Phase F; live staging cookie proof pending `USYD-814`) |
| 16 | `USYD-338` | `In Progress` | High | `Partially implemented` | `POST /api/v1/auth/refresh` (implemented & PHPUnit PASS; live staging rotation proof pending `USYD-814`) |
| 17 | `USYD-344` | `To Do` | High | `Verified implemented` | `GET /api/v1/programs` (API `#85`/`#84` merged; Phase F HTTP `200` AR PASS) |
| 18 | `USYD-345` | `To Do` | High | `Verified implemented` | `GET /api/v1/programs/{programId}` (API `#85`/`#84` merged; Phase F HTTP `200` / `404` RFC 7807 PASS) |
| 19 | `USYD-406` | `To Do` | High | `Verified implemented` | `GET /api/v1/public/markets` (API `#85`/`#84` merged; Phase F HTTP `200` AR PASS) |
| 20 | `USYD-407` | `To Do` | High | `Verified implemented` | `GET /api/v1/public/pricing` (API `#85`/`#84` merged; Phase F HTTP `200` EN PASS) |
| 21 | `USYD-514` | `In Progress` | High | `Partially implemented` | UX-PUBLIC-001 Marketing Home (SSR `200` verified; awaits `USYD-65` approved media) |
| 22 | `USYD-515` | `In Progress` | High | `Partially implemented` | UX-PUBLIC-002 Programs Directory (SSR `200` verified; live catalogue API ready) |
| 23 | `USYD-516` | `In Progress` | High | `Partially implemented` | UX-PUBLIC-003 Program Detail (SSR `200` verified; live catalogue API ready) |
| 24 | `USYD-528` | `In Progress` | High | `Verified implemented` | UX-AUTH-003 Login screen (Web `#35` merged `ed3559d`, SSR `200` verified; staging cookie E2E pending `USYD-814`) |
| 25 | `USYD-809` | `To Do` | High | `Blocked` | Pre-launch gate: legal identity, eligible markets, minors, privacy consent (Owner/Legal) |
| 26 | `USYD-810` | `To Do` | High | `Blocked` | Pre-launch gate: Quran license, competition terms, age modes, tagline, badges (Owner/Academic) |
| 27 | `USYD-811` | `To Do` | High | `Blocked` | Pre-launch gate: LiveKit vendor & region/DPA/PoC acceptance (Owner/Vendor) |
| 28 | `USYD-812` | `To Do` | High | `Blocked` | Pre-launch gate: commercial price books, renewal/refunds, payroll terms (Owner/Finance) |
| 29 | `USYD-813` | `To Do` | High | `Blocked` | Pre-launch gate: support staffing & break-glass safeguarding policy (Owner/Ops) |
| 30 | `USYD-814` | `In Progress` | Highest | `P0 release blocker` | First-party staging Web/API ingress & host-only session boundary (Web `#38` merged; operator cutover required) |

---

## 3. Core MVP Wave 2 Runtime Endpoints & Portals (All Merged on `main`)

| Key | Status | Classification | Merged PR / Phase F Verification |
|---|---|---|---|
| `USYD-357` | `In Progress` | `Verified implemented` | API `#63`/`#86`/`#87` (`GET /api/v1/bookings`) — Phase F isolation `A=1, B=0` HTTP `200` PASS |
| `USYD-358` | `In Progress` | `Verified implemented` | API `#65`/`#86`/`#87` (`POST /api/v1/bookings`) — Phase F `201` reserve, `201` idempotent replay, `409` conflict PASS |
| `USYD-361` | `In Progress` | `Implemented but requires verification` (kept open: VIDEO contract unapproved) | API `#60`/`#86`/`#87` (`POST /api/v1/lessons/{id}/join`) — Phase F `200` (`can_join: true`), `403` cross-learner PASS |
| `USYD-362` | `In Progress` | `Verified implemented` | API `#66`/`#86`/`#87` (`POST /api/v1/lessons/{id}/report`) — Phase F `201` draft, `200` publish PASS |
| `USYD-363` | `In Progress` | `Verified implemented` | API `#64`/`#86`/`#87` (`GET /api/v1/lessons/{id}/report`) — Phase F `404` draft hidden, `200` published PASS |
| `USYD-366` | `In Progress` | `Verified implemented` | API `#62`/`#86`/`#87` (`GET /api/v1/subscriptions`) — Phase F `200` own-only `A=1, B=0` PASS |
| `USYD-411` | `In Progress` | `Verified implemented` | API `#61`/`#86`/`#87` (`POST /api/v1/me/checkout-quotes`) — Phase F `200`, `checkout_enabled: false`, exact minor units PASS |
| `USYD-415` | `In Progress` | `Verified implemented` | API `#70`/`#86`/`#87` (`GET /api/v1/booking/available-slots`) — Phase F `200` PASS |
| `USYD-537/538/539/541/564` | `In Progress` | `Verified implemented` | Web `#39` (`5839ea9`) — typed MVP API client & learner portal, SSR `200` + `noindex` PASS |
| `USYD-574` | `In Progress` | `Verified implemented` | Web `#40` (`5d0fced`) — teacher portal, report editor & admin console, SSR `200` + `noindex` PASS |
| `USYD-632` | `In Progress` | `Verified implemented` | Web `#34` (`fd5b09d`) — localized server quote review panel merged |

---

## 4. Remaining Open PR Queue (`2026-12-27`)

- **`mykholy/usayd-api` (`3` open — Dependabot only):** `#79` (`laravel/framework` 13.46.0 → 13.49.0), `#80` (`nunomaduro/collision` 8.9.6 → 8.10.0), `#81` (`phpunit/phpunit` 13.5.2 → 13.5.5).
- **`mykholy/usayd-web` (`0` open).**
- **`mykholy/usayd-delivery` (`0` open after Phase F PR merge).**
- **Flutter read-only (`50` unresolved `flutter`-labeled issues):** Owned by mobile owner; untouched.
