# Usayd Academy — Active Work (Post-Wave 2 / Phase F Complete)

**Updated:** `2026-12-27`  
**Cross-VM Atomic Lock Ref:** `mykholy/usayd-delivery` → `refs/heads/ops/execution-lock` (managed via `automation/execution_lock.py`, Git Data API CAS `force: false`).  
**Isolation rule:** `usayd-api`, `usayd-web`, and `usayd-flutter` working trees are spotless on `main`; only `usayd-delivery` is modified for Phase F ops sync.

---

## 1. Completed `2026-12-27` Wave 1, Wave 2 & Phase F Summary

| Phase / Worker | Repository | Final `main` SHA | Key Outcome |
|---|---|---|---|
| **Wave 1 + 2 Backend** | `mykholy/usayd-api` | `7e2d5f1` | `18` PRs merged (`#83`, `#82`, `#73`, `#74`, `#58`, `#77`, `#62–66`, `#70`, `#55`, `#52`, `#85`, `#84`, `#86`, `#87`); OpenAPI `0.5.0` (`27` paths, `31` ops), `22` migrations. |
| **Wave 1 + 2 Web** | `mykholy/usayd-web` | `5d0fced` | `6` PRs merged (`#34`, `#11`, `#38`, `#35`, `#39`, `#40`); `12` App Router routes, typed MVP API client, learner/teacher/admin portals, `90` unit / `212` CI E2E. |
| **Wave 1 Ops & Lock** | `mykholy/usayd-delivery` | `39ce198` | `2` PRs merged (`#33`, `#34`); Jira Cloud REST v3 client, durable cross-VM execution lock, and initial 8 `ops/*.md` docs. |
| **Phase F Full-Stack QA** | `mykholy/usayd-delivery` | *(this PR)* | Full API suite (`292 passed, 1 skipped, 0 failed`, MySQL + Redis + ClamAV 1.5.5), `22/22` reversible migrations, Web suite (`90/90` + build), integrated `36/36` HTTP E2E checks across all 8 workflows, and full `ops/*.md` sync. |
| **Mobile (Read-Only)** | `mykholy/usayd-flutter` | `ffb133b` | Untouched (`50` unresolved `flutter` issues owned by mobile owner). |

---

## 2. Complete `2026-12-27` Merged PR Log (`26` PRs across 3 Repos)

### `mykholy/usayd-api` (`18` PRs)
| PR | Merge SHA | Merged (UTC) | Summary |
|---:|---|---|---|
| `#83` | `11eef7d` | `09:33:23Z` | `fix(security): patch nesbot/carbon 3.17.0 and predis/predis 3.8.2` |
| `#82` | `949c1b1` | `09:35:29Z` | `test(outbox): isolate queue driver in artisan worker command test` |
| `#73` | `0baf7c2` | `09:38:05Z` | `USYD-T0025: reject non-replayable cookie responses atomically` |
| `#74` | `0e0b641` | `09:39:59Z` | `USYD-T0038: reconcile IAM contract and correct verification status` |
| `#58` | `0d3b83c` | `09:42:25Z` | `USYD-T0053: PAY canonical subscription lifecycle candidate (USYD-99)` |
| `#77` | `223fdd5` | `09:44:20Z` | `USYD-T0044: teacher catalogue publication policy candidate` |
| `#62` | `47d99e9` | `09:46:22Z` | `USYD-T0331: Own-subscription application query and scope tests (USYD-366)` |
| `#63` | `63a6fb0` | `09:48:18Z` | `USYD-T0322: Learner and teacher scoped schedule query (USYD-357)` |
| `#64` | `5e6019d` | `09:50:14Z` | `USYD-T0328: Published lesson report read boundary (USYD-363)` |
| `#65` | `f45d268` | `09:52:25Z` | `USYD-T0323: transactional booking reservation application candidate (USYD-358)` |
| `#66` | `e137fa4` | `09:54:43Z` | `USYD-T0327: scoped teacher report draft action (USYD-362)` |
| `#70` | `22dcbfe` | `09:56:39Z` | `USYD-T0380: bounded learner availability query candidate (USYD-415)` |
| `#55` | `c941d6f` | `09:58:35Z` | `USYD-T0043: CURR public catalogue review candidate (USYD-89)` |
| `#52` | `01ba6c6` | `10:01:17Z` | `USYD-T0041: GEO market and pricing contract review candidate (USYD-87)` |
| `#85` | `0cf1014` | `10:15:28Z` | `feat(catalog): schema, Application ports & Eloquent reader (USYD-344, 345, 406, 407)` |
| `#84` | `982322d` | `10:18:15Z` | `feat(catalog): public markets, pricing & programs runtime API (USYD-344, 345, 406, 407)` |
| `#86` | `4fe5844` | `10:28:07Z` | `feat(core-mvp): migrations and Eloquent adapters for all 6 merged ports` |
| `#87` | `7e2d5f1` | `10:37:38Z` | `feat(core-mvp): booking, lesson join, reports, subscriptions & quote API v0.5.0` |

### `mykholy/usayd-web` (`6` PRs)
| PR | Merge SHA | Merged (UTC) | Summary |
|---:|---|---|---|
| `#34` | `fd5b09d` | `09:37:59Z` | `USYD-T0592: Localized server quote review panel (USYD-632)` |
| `#11` | `77395dc` | `09:41:15Z` | `USYD-T0067: browser cookie session and CSRF transport (USYD-112)` |
| `#38` | `4879863` | `09:44:52Z` | `USYD-814: fail-closed staging session ingress candidate` |
| `#35` | `ed3559d` | `09:48:34Z` | `USYD-T0493: interactive browser login verification candidate (USYD-528)` |
| `#39` | `5839ea9` | `10:15:31Z` | `feat(USYD-537): typed MVP API client and learner portal (USYD-538, 539, 541, 564)` |
| `#40` | `5d0fced` | `10:26:09Z` | `feat(USYD-574): teacher portal, report editor, and admin operations console` |

### `mykholy/usayd-delivery` (`2` PRs prior to Phase F)
| PR | Merge SHA | Merged (UTC) | Summary |
|---:|---|---|---|
| `#33` | `e562522` | `09:11:16Z` | `chore(jira): add reusable Jira Cloud REST v3 client, tests, and docs` |
| `#34` | `39ce198` | `09:32:11Z` | `ops: add durable cross-VM execution lock and 8 operational state docs` |

---

## 3. Open Items Remaining After Phase F
- **`usayd-api` Dependabot PRs (`3` open):** `#79` (`laravel/framework`), `#80` (`nunomaduro/collision`), `#81` (`phpunit/phpunit`).
- **`usayd-web` open PRs:** `0`.
- **`usayd-delivery` open PRs:** `0` (after Phase F PR merges).
- **Durable execution lock:** Acquired for Phase F (`12e3b5c16fb0cfe59ffc204b75e2f41a506bf650`, owner `phase-f-qa-worker`, task `USYD-64`); released immediately after Phase F PR merge.
- **Next human/operator actions:** Real staging deploy + Cloudflare/S3/backup-restore drills (`USYD-64/71/77/814`), OpenAPI `0.5.0` consumer pin update in `usayd-web` (`USYD-80`), and owner approvals (`USYD-809..813`, `USYD-65`).

---

## Recovery Complete — Lock Released Next (2026-12-27T16:00Z)

- All unblocked MVP recovery work (Phases 1–5) completed on `2026-12-27`.
- Cross-VM execution lock released immediately after this delivery PR merges.
- Zero open PRs remaining in `usayd-api`, `usayd-web`, or `usayd-delivery`.
- `usayd-flutter` remains untouched (read-only).
