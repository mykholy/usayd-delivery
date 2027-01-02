# Final Release Candidate Checkpoint (`2027-01-02T03:37Z`)

- `usayd-api` `main` & Forge staging: `1bf7080132bc8ec0374be7c8c508c2fc50671053` (**OpenAPI `0.23.0`**, `92` ops / `81` paths; PRs `#128`–`#130`, `#132`–`#134` merged; `0` open PRs).
- `usayd-web` `main` & Forge staging: `dfd61edfbfa99d8e8a65f7e1639966a0bcc86173` (`0` open PRs; PRs `#77`–`#78` merged; **`26/26` staging routes HTTP 200**).
- `usayd-flutter`: `ffb133be55cb3f1c5fcc19f8df6c780be9065bc4` (strictly read-only / untouched; see `ops/FLUTTER_CONTRACT_HANDOFF.md` for 2 read-only compatibility findings).
- Real unmocked 27-step E2E: **`27/27` PASS (`zero_direct_sql_updates=true`)**; Real Chrome browser QA v2: **`8/8` PASS (`12` screenshots, `0` `pageErrors`)**.
- Live paginated Jira (`9` pages): **`815` total | `152` Done (+5: `USYD-586, 592, 596, 600, 604`) | `624` To Do | `23` In Progress | `16` In Review (-5) | `663` unresolved | `24/30` launch-critical unresolved**.
- **Owner Next Actions:** (1) Enable `STAGING_LOGIN_ENABLED=true` on Forge Web site `3538212` (keeping `usaydacademy.com` strictly locked) and rebuild/restart; (2) Run `php artisan usayd:ensure-staging-admin --email=<owner-email>` on Forge API site `3538206` to provision admin credentials safely; (3) Complete external gates `USYD-65`, `USYD-809`–`USYD-813`, `USYD-93` (2-adult LiveKit PoC, legal/commercial/safeguarding approvals) before public production launch (`NO-GO`).

---

# Swarm Final Delivery Checkpoint (`2026-12-28T16:00Z`)

- **All Swarm PRs Successfully Merged & Staging Verified:**
  - `usayd-delivery` PR #41 merged (`574c2f6`).
  - `usayd-api` Swarm PRs #100–#112 merged (`main` @ `2ee3a1a`, OpenAPI **`0.15.0`**, `69` ops, migrations `000030` & `000031`).
  - `usayd-web` Swarm PRs #49–#55 merged (`main` @ `92d0064`, 8/8 staging routes PASS, `/classroom/test-id` HTTP 200, `/login?staging=1` fail-closed).
  - `usayd-flutter` strictly read-only and untouched (`ffb133b`).
- **Live Jira Counts:** **`815` total | `138` Done | `643` To Do | `23` In Progress | `11` In Review** (`677` unresolved = `33` Epics + `644` non-Epics; `24` `launch-dec2026-critical` unresolved).
- **Next Operational Steps:** Await owner authorization for public production cutover and flutter promotion.

---

# 9 Dec owner-prioritized execution — week-one core journey

Read [WEEK_ONE_CORE_LAUNCH_2026-12-09.md](../management/WEEK_ONE_CORE_LAUNCH_2026-12-09.md) first for current priorities. Target Dec 16 (stretch); actual subscription, schedule, secure meeting, teacher report, learner report. Preserve existing source, dependencies, and gates. Select independent concrete slices in batches; do not inflate PR count with empty branches. Draft candidates before dependencies may be reviewed, but no unapproved schema/route/activation. API #57–60 and Web #29–32 created and linked to Jira (10462–10470). Initial six CI passed; remaining checks pending. Existing hourly workflow should use this priority when reading repository instructions. No Flutter changes.

---

# Next actions — verified 2026-12-04

Source: [LIVE_DELIVERY_STATE.json](LIVE_DELIVERY_STATE.json). Candidate S00–S03 remain incomplete.

1. S03 Web: PRs #2/#3 merged; USYD-109 fonts/component coverage/visual evidence and USYD-110 authenticated preference contract remain open. USYD-111 layouts, USYD-112 HTTP/typed SDK, USYD-113 forms, USYD-114 accessibility harness next, respecting contract dependencies.
2. API: PR #41 Predis merged with real tests; #33/#37 requested rebase. USYD-80 approved release artifact/consumer parity remains pending. USYD-743 partial offline intake.
3. USYD-71 storage legal/DPO/real AWS evidence and USYD-77 actual staging provisioning deferred by owner. USYD-78 operational acceptance, USYD-64 release coordination and USYD-65 authentic content remain open. Owner decisions still outstanding in S00.
4. Local-only engineering review with protected merge, no fabricated specialist approvals. Flutter read only; do not change mobile code or issue states. Preserve original source hashes.


## API handoff — 2026-12-04
API #43 Laravel 13.44.1 security patch, #42 mobile Postman/HTTP smoke, #44 two read-only regional routes merged. Current main ff980609af28d7aba84a3016b80d9024731845cf; OpenAPI 0.2.0, 18 operations. User handles deployment; no live base URL claimed. Flutter untouched. USYD-86 In Progress; preference PATCH/quiet hours/theme and account integration next. USYD-80/77 remain In Review. Dependabot #33/#37 requested rebase.


## Verified 2026-12-05 update
API #33 and #45 merged; main d95ea1cbf38ccb857ae3cc7829bf8a502388eb6c. OpenAPI 0.3.0: 19 operations; 184 tests / 1804 assertions; actual HTTP GET/PATCH/GET preferences roundtrip passed. Locale/timezone only, no country/payment/booking changes. USYD-86 and USYD-110 remain In Progress. #37 needs fresh rebase. Owner handles staging deployment. Delivery #4 approved educational chat/subscription scope; BOOK/PAY contracts (USYD-92/99), proposed gaps USYD-771, chat USYD-757 and safeguarding USYD-785 not yet implemented. Preserve approved scope and original sources; Flutter read only.


## Verified 2026-12-06 update
Owner approved 21 recommendations in merged Delivery #6; USYD-37/42/48/50/52 Done, USYD-65 In Progress. API #46 merged at 16322fbb6792b1deb04e3fbfcd21dee9cf4d130b with S3 prefix CI and no secret values. Staging URLs supplied, actual readiness not verified. Rotate disclosed credentials; validate isolated IAM/real AWS and legal retention, gather individually approved specialist evidence. See management/OWNER_DECISION_REGISTER_2026-12-06.md. S00 17/32, S01 9/10. Continue business API development without enabling unapproved production features. Flutter read only.


## 2026-12-06 — staging verification checkpoint
Owner confirms setup complete. API PR #47 merged at 38f9048dcd053795c0ed994c9b06899f4f820150; 187 tests / 1832 assertions; read-only `php artisan usayd:verify-staging-storage` available after deployment, with explicit prefix listing checks, mocked CI only. External health URLs could not be accessed by the review tool. No live credentials used. Jira 18 issues labeled with owner decision / specialist or external evidence distinctions; statuses unchanged. USYD-71/64/77/78 updated; no sprint closure asserted. Continue feature development with sensitive production flags off.


## 2026-12-06 — actual staging listing & project-wide status
Operator provided real staging S3 listing PASS (own prefix allowed, production/root denied); 14 migrations Ran, deployed SHA 38f9048d; HTTP readiness previously FAILED, no successful rerun. API #37 merged at 64bb2c919670d253f1d49707e7db6a0535f83209 (187 tests/1832 assertions). Web #4 merged at dd3269d1849d8934097fc4c0bf9a58b817a550e1 (14 Playwright tests, lint/typecheck/build/unit green), USYD-113 In Progress. Full candidate sprint snapshot: automation/ALL_SPRINT_STATUS_2026-12-06.md, 775 tasks/64 Done, 68 unmapped; no Flutter mutations or unverified production claims.


## 2026-12-06 — owner decision scope closure
Delivery #10 merged at 0a46d6f08af08466733bd04177e7a39296893a4c; thirteen owner direction records now Done after documented explicit scope split and actual Jira links to five open release gates USYD-809–813. No original acceptance requirement waived. S00 30/32, S01 9/10. USYD-64/65/71 remain open for actual execution evidence. Owner reports server working, prior strict health rerun not supplied. No sprint closure or production activation asserted. See management/S00_DECISION_CLOSURE_AND_RELEASE_GATES_2026-12-06.md.


## 2026-12-06 — storage, content and typed API increments
API #48 merged e65b5b7d2dbb1652dfea2a9ac0c66a1f830d2a57 (188 tests / 1842 assertions); default listing remains read-only, optional synthetic staging object roundtrip needs actual operator execution. Web #5 merged b02e24dcf7fb69780ad30c83031c7e0ba5ad749d; USYD-112 In Progress, typed read boundary and pinned 0.3.0 excerpt. Delivery #12 merged 53f2102a4d99231db289941fddac56b75b8266fe; 40 content slots in 11 screens inventoried and coordinated staging checklist prepared; no actual approvals inferred. S00 30/32, S01 9/10, S02 7/10, S03 4/10. No new Done; no sprint closure. Owner deploys; Flutter untouched.


## 2026-12-06 — accessibility, layout and deployed-contract evidence
Live Jira label snapshot S00 30/32, S01 9/10, S02 7/10, S03 5/10 (five remaining In Progress). USYD-114 Done after Web #6 merge 0e729a5473dad7203017a5acd254618dd4ed55b9, 16 axe/Playwright combinations per project. Web #7 merged e608da5fddcbc91e10a0f6d67c5b92d71221f6ca; USYD-111 In Progress, reusable layout shells and actual localized 404/error boundary, no activated role routes. Web CI and deterministic review passed; CodeRabbit quota unavailable on #7. API #49 head a99cc73f4c3d6903f0cdd97a414c56c1af17b8aa green API CI/security/deterministic review, open at checkpoint; USYD-77 In Review, ten credential-free GET checks in two languages against isolated API, actual staging output not obtained. USYD-80 static match of 3 operations and 4 schemas verified earlier; signed release/consumer evidence still outstanding. IAM USYD-84 depends on USYD-80. Booking/payment/chat contracts and safeguarding decisions remain separate; no invented endpoints, no production or Flutter changes. Prioritize real session and approved contract work, not artificial closure.


## 2026-12-06 — review corrections and API smoke merge
API #49 fixed premature PASS logging, added two regression checks, and merged at ad5e63be13ae2e7eb5eaaada6add95d9a4356ee9 after exact-head CI 47687321590, security 47687321563 and independent review 47687321549; CodeRabbit reviewed the corrected head with no unresolved threads. USYD-77 remains In Review pending actual staging and recovery evidence. Delivery mirror and Jira mapping synchronized. Web #8 (USYD-113) RFC7807 form mapper and duplicate preference submission rejection passed Web CI 47687572014; PR was open when this checkpoint was prepared. No Flutter or production changes.

Web #8 subsequently merged at a1286ee85be09f3f2001b4d406f5ac34723ed9df after exact-head Web CI 47687572014, independent review 47687571978, Automated Quality Gate V2 47687571994 and CodeRabbit review with no unresolved findings. USYD-113 remains In Progress pending product form integration.


## 2026-12-06 — regional SDK and verified checkpoint
Delivery #14 merged f7bb0edebeb701a9eafcf080019b3aacbe5a8e3d after delivery-integrity 47689479010; API #49 test totals independently verified in job 146201679316. Web #9 merged 402983fa29c2046b46699bebfe28ee3eff9329e6 after Web CI 47689797497, independent review 47689797433 and Quality Gate V2 47689797353; 28/28 unit tests including six regional PATCH tests, browser E2E passed. CodeRabbit quota unavailable; exact diff reviewed and no unresolved threads. USYD-112 remains In Progress: typed own-account locale/timezone update with idempotency, no session/CSRF integration. Staging URLs could not be reached from the external inspection tool; neither outage nor successful staging verification is asserted. No ticket closure, Flutter modification or deployment.


## 2026-12-06 — complete contract intake and session CI evidence
Web #10 merged 76a76a9bcede096ad63217f5694fac3154ae09f6 after exact-head Web CI 47695109552, independent review 47695109570, quality gate 47695109574 and CodeRabbit review; 32/32 unit tests and browser E2E passed. Verified producer main CI artifact 16003482801, contract v0.3.0 SHA256 e2456841204da8b6158924aa0f840150fd6692e970602978ecf0aba9a3cda067; full Web pin and 19 operations checked. Not a signed durable release. API #50 exact head 75de8b385609a18634f63536b18b4b37fac73b1c CI 47695531495 job 146227514312 passed 188 PHPUnit tests/1842 assertions, four new Python unit tests and ten real cookie/CSRF HTTP checkpoints against isolated Laravel. Earlier stateful GET 500 was traced to MissingAppKeyException in isolated CI child; fixed by ephemeral masked CI-only key. PR open at this checkpoint, external review processing. USYD-77/80/112 statuses unchanged; actual deployed staging, browser session/CSRF, MFA/guardian and Flutter acceptance not established. No deployment or Flutter modification.

API #50 subsequently merged 0927a2ff6b8625f87a1dce91147da00cf7fc2e45 after exact-head CI 47695531495, security 47695531488, independent review 47695531587 and CodeRabbit minimal-risk review on exact head. No unresolved threads; USYD-77 remains In Review. The separate PR #50 CI evidence records verified 188/1842 and ten session checkpoints; earlier #49 evidence is retained with its original identity.


## 2026-12-07 — administrative S00/S01 closure
S00 and S01 are Closed in Jira; actual historical completion 30/32 and 10/11 respectively. USYD-64/65/71 carried to active S02 with unchanged states and planned labels. S02 actual board 32/47 Done. See management/S00_S01_CLOSEOUT_2026-12-07.md for evidence and operator checks. Do not interpret closure as completed acceptance or public launch.


## 2026-12-07 — actual staging recovery evidence
Operator supplied deployed API 0927a2ff6b8625f87a1dce91147da00cf7fc2e45, 14/14 migrations Ran, CLI DB/Redis PASS and active Redis/Nginx. At 14:44:18 UTC public Cloudflare HTTPS, local Nginx HTTPS and Laravel kernel health returned 200 with database/redis connected. At 14:47:10 UTC curl AR/EN returned healthy HTTP 200. Python strict readiness and ten-check contract smoke still FAILED before first checkpoint; client differential not established. AWS staging listing allowed, production/root listing denied, and explicit synthetic object write/read/encryption/cleanup request PASS; earlier cleanup failure not reproduced. No production object accessed; cross-prefix object IAM, bucket public access, scanner freshness, retention and isolated recovery still separate gates. USYD-64/71/77 remain In Review; Jira comments 10354–10356. No changes to AWS or server performed by assistant. Do not weaken readiness or bypass WAF; compare authorized HTTP clients and inspect edge security events if needed.


## 2026-12-07 — deployed contract PASS via curl
Operator used committed verify_staging_contract_readonly validators with an explicit curl transport. All ten GET checks passed (AR/EN: strict healthy DB/Redis, Cairo timezone, invalid country 422 RFC7807, anonymous profile/preferences 401 RFC7807, exact content language/media type and response validation). Curl HTTP/1.1 returned 200; urllib returned 403 via Cloudflare, Ray a6645f437c631e37-AMS. Exact edge rule unconfirmed; no policy bypass or disabled protection. This is actual deployed contract acceptance for the alternate client, not a pass of the original urllib scripts. Deployed API 0927a2ff6b8625f87a1dce91147da00cf7fc2e45, 14/14 migrations, AWS synthetic roundtrip already recorded. Authenticated browser/mobile, recovery/rollback and independent storage policy evidence remain outstanding. Jira comments 10357/10358; no status closure.


## 2026-12-07 — verified Web data display closure and project count
Web #12 merged f2ce31aa8168f410c00024c425a43eac09680ca4, exact-head CI 47879223552 (37/37 unit, job 146839125078; 60/60 browser, job 146839124385), independent review 47879223632 and quality gates 47879223811/47879690229; CodeRabbit reviewed exact head, zero unresolved threads. USYD-117 transitioned Done after comment 10363. Actual admin screens remain separate. API #51 documentation merged d6c06e4b5a522bb61ff82c2f631384d4e4e1a0cb after checks 47795052010/47795052126/47795052108; current deployed SHA unverified, prior deployed 0927a2ff evidence retained. Actual Jira counts: 79/780 non-Epic Done, 701 remaining, 23 In Progress and 10 In Review. S02 active 32/47 Done. Original candidate plan has 91 groups (707 original tasks; 1588 fullstack points, 145 Flutter points), not scheduled commitments. Prioritize end-to-end core learning and subscription vertical slices rather than treating all candidate groups as sequential dates. Web #11 needs independent authentication approval; real browser/mobile, recovery, public content, retention and market activation gates remain. No Flutter changes or deployment triggered manually.


## 2026-12-07 — December critical path checkpoint
Web #13 merged 056916c6eadd602fa329ccba15a8a8599ec3d9f3 (40/40 unit, 62/62 Playwright, CI 47888892723, CodeRabbit quota unavailable); #14 merged 3bc6a5b2b0885ff4941b7e5f4edbffeae207d870 (40/40 unit, 66/66 browser, CI 47892140508, exact-head CodeRabbit reviewed, no threads). Real prelaunch informational homepage and SEO implemented; USYD-115/514 remain In Progress for real catalogue and public acceptance. API #52 opened for USYD-87, GEO public reads candidate with 13 route classifications, no runtime implementation or approved baseline; CI not yet observed. Jira comments 10367–10370 and launch-critical label added to USYD-87. Existing implemented 0.3.0 unaffected. The 31 December MVP target remains conditional; prioritize actual safe vertical slices and do not close specialist acceptance by assertion. No Flutter/production changes.


## 2026-12-08 — program details, staging verification and login checkpoint
Web #15, #16 and #17 merged; exact CI runs 47902764248 (40/74), 47918298623 (40/82), 47929064879 (43/82). #16 final CodeRabbit exact head reviewed; #15 and #17 quota unavailable. Actual merged Web main 980774f7e65913803c4566e30175325f506f9183. USYD-515/516/119 retain In Progress because live catalogue and immutable deployment evidence are outstanding. Web #18 closed login route submitted for USYD-528, no credential collection or auth invocation; CI/review pending. API #52 latest correction 18d924196fbc0608c1e140c2f66b50b54cac623f has 6 direct structural checks, all prior threads resolved but no workflow result; proposal only. Jira comments 10376/10384/10385/10386/10387. No production, Flutter or permission changes.


## 2026-12-08 — protected merges and exact contract evidence
Directly verified active Rulesets 28216787 (Web), 28216518 (API), 28216946 (Delivery): required checks, strict current base, resolved threads, no bypass actors. Normal squash merges: Web #22 at 6233a4f0eefc3c89442343c3b2fae980fecd3586; API #54 at 82a90fa0a91ed5a2fa7e80c9f02062ff0018f9e8; Web #24 at 28d693d5526a26a472be5d7be1a95ca22890f48d. Exact-head CI passed for all three; Web #24 post-merge main CI not confirmed at this checkpoint. API main CI 48067668213 passed; downloaded artifact 16171177030, verified commit, SHA256, 19 operations, 26 publication/intake tests and byte identity with Web pinned blob d3e0e4378a2e74a0708b539a22904c92407dee86. Candidate only, not a signed release or staging deployment. Web #21/#23/#11 and API #52 updated to latest main with non-overlapping files; actual pending gates recorded in LIVE_DELIVERY_STATE.json. Jira USYD-111/80/109/87/514/528/112 updated (10418–10425). Candidate S00–S03 refreshed live; no status closures, no Flutter or production changes.


Later same-day checkpoint: Web #21 normal protected squash merged at f044fa6590bc2a8e22d9d92c34d1c8e91928963d; exact-head Web CI 48069067822, independent review and quality gate passed, CodeRabbit neutral, no unresolved threads. Web #24 post-merge main CI 48068846084 passed. Web #23 and #11 fast-forward synchronized to the new main; fresh runs 48070001503/48070011459 pending. No deployment or runtime activation inferred.


Later 2026-12-08: Web #23 merged at 49945ecc1e2bdec4dcc9e8e4b99378b3a04fa2b3 after exact-head CI 48070001503, independent review and quality gate; no unresolved threads. Authentication remains inactive. Web #11 synchronized to 1fbff1f62f03c1417062cab29064dfb6dd97ee71, fresh checks and independent security approval pending. Reconciled API #52 current-head CI in the live overlay; contract remains a proposal.


## 2026-12-08 — form quality checkpoint
Web #23 main CI 48105123767 passed. Web #25 fixture JSX corrected at d773900; 114 browser cases passed, eight new fixture cases failed only the missing page H1 axe rule. Corrected at 1f4713c7; fresh CI 48137191336 pending. Web #26 focus fallback created at 84e56e8; fresh CI 48137040812 pending. Independent review and quality gate passed on both current heads. USYD-80 remains In Review, blocking CURR USYD-89 and dependent USYD-344/345. No live catalogue or auth activation. Jira comments 10435–10438. No Flutter changes; prior sprint status snapshot remains historical.


## 2026-12-08 — radio cards merge and CURR candidate
Web #25 merged at 3582e0d7a530fcbcb30657d7adcf45c7f0282549; exact CI 48137191336 and main CI 48154854326 passed. Delivery #25 merged 45fb47a0dd5aa1a9858243abbb92248354247394, main CI 48154868069 passed. Web #11 synchronized 30c5afc; CI 48154989256 passed, security/staging approval still pending. Web #26 synchronized and green at cf8690f6, then corrected focus-stealing review finding; new head 1d7b398, E2E pending. API #55 at 120a42a9 prepared CURR public list/detail proposal and nine-operation register, three static tests; API CI 48156017987, independent review and security passed; technical/academic/GEO/USYD-80 approvals pending. No API activation, production change or Flutter modifications. Jira 10439–10443.


## 2026-12-08 — launch readiness and parallel work
Verified live Jira: 79/780 non-Epic Done; API/Web-labelled 15/602 Done; 29 launch-critical seed issues, after USYD-89 actual transition 5 In Review / 10 In Progress / 14 To Do. Actual active sprint 32/48 Done; candidate S00–S03 51/62. Web #26 merged 8cddb24; CI 48156276476 and main CI 48168373439 passed. Delivery #26 merged 8863add; main CI 48168386138 passed. Web #11 synchronized 929f6ab, CI 48168787765 green but security/staging gate pending. API #55 corrected localization headers, equivalent 404 semantics, safe path identifiers, bilingual descriptions at f106540; CI 48168690244, independent and security passed. Web #27 skip navigation 6c812c8, quality/independent passed, E2E pending. USYD-89 transitioned To Do → In Progress; technical approval and USYD-80 prerequisite unchanged. Jira comments 10444–10448.
Target Dec 31: aim for closed-gate premium public preview first; adult-only limited pilot only with real IAM, approved market/catalogue, profile/teacher/booking, safe lesson workflow and applicable legal, storage, support, recovery and release gates. Paid checkout, minors, LiveKit recording, AI, full library and GCC expansion excluded unless independently approved and accepted. No production or Flutter edits. See management/DECEMBER_LAUNCH_TARGET_2026-12-07.md; milestones are conditional, not commitments.

Web #27 follow-up: theme-aware focus contrast finding fixed at 8e98b16; fresh CI pending. Previous head evidence remains historical.


## 9 Dec core journey — second batch
API #57/#59 and Web #29 merged; exact heads and current main recorded in `dec09_core_journey` in both live overlays. New API #61 quote arithmetic, Web #33 agenda, Web #34 quote review opened as drafts; USYD-411/537/632 moved to In Progress, comments 10471–10475. Remaining candidates require current-base checks and approval boundaries. No live end-to-end acceptance. The older S00–S03 scoped snapshot is unchanged; core journey tickets are recorded separately.


9 Dec later checkpoint: API #60 join timing and Web #33 schedule agenda also merged after exact-head green CI; current API main 443aded and Web main efe6b43, post-merge runs 48316756802 / 48316774292 in progress. API #61 and #58 previously green; require current-base CI. Web #34 155 passed/1 existing document-title failure; unchanged rerun requested. Jira comments 10476–10481. Scope remains components and domain rules, no real paid flow, meeting or report proven.


## 9 Dec application integration batch
Web #30 and #31 merged normally (1c86a2a, 00900c4), required checks green; last Web main CI in progress, API main 443aded CI/security green. API #62–66 created as draft Application queries/actions (scope, booking transaction port, report writer), all five API CI/security/independent green including booking fix b0de20b. No actual database adapter, HTTP route, transactional MySQL test or production activation. Web #35 stacked on #11 adds interactive login and own profile verification, unmounted; lint corrected a74d444, governance denies non-main target, retarget after independent IAM approval. Web #32/34 resynchronized; fresh CI required. Five Jira transitioned In Progress, comments 10482–10496. Hourly automation prompt updated toward Dec16 stretch end-to-end and independent batches, not guaranteed. Dec 9 core overlay updated separately from original scoped foundation. Remaining actual release gates unchanged.

## 13 Dec verified checkpoint
Web #36 and Delivery #29 are merged and post-merge CI passed. Web public smoke was 8/8 and the API health check was healthy, but neither reports a verified deployed revision. Use the [staging evidence record](../architecture/STAGING_OPERATIONAL_EVIDENCE.md) to track release identity, authenticated acceptance, and independent restore and rollback evidence. For the next launch slice, settle [USYD-92](https://mykholy.atlassian.net/browse/USYD-92?focusedCommentId=10516) before wiring USYD-415; Web #37 is presentation only. No change to S00–S03 totals, production readiness or Flutter.

## 13 Dec — report regression and booking branch refresh
API #64 (USYD-363) rejects blank lesson identifiers and adds three regression tests; synchronized head `f334bf9`, current-base API CI 49113318353, security 49113318234 and independent review 49113318233 passed. Web #37 (USYD-538) synchronized without file overlap at `43c1741`; quality and independent checks passed, Web CI 49113319996 pending at checkpoint. API #63 (USYD-357) current-base exact-head checks passed; no runtime proof or independent technical/security approval. Jira comments 10550–10551 recorded. All candidates remain drafts; no runtime route activation, MySQL/HTTP/E2E acceptance, production or Flutter changes. Preserve S00–S03 totals. See `dec13_report_booking_followup` in LIVE_DELIVERY_STATE.json.


## 13 Dec — core journey execution follow-up
API #61 merged at `95d7e50` and main CI/security passed. Web #37 merged at `b0d4794` after all exact-head checks and CodeRabbit passed; main CI not yet verified. API #62 refreshed at `31687b7`, duplicate/malformed/oversize list checks and four regression tests, API/security/independent CI passed. API #70 (USYD-415) opened as draft at `024635a`, bounded scoped availability query, six unit tests, security/independent passed and API CI in progress at checkpoint; Jira In Progress. Jira comments 10553–10559. Live count 97/780 Done; launch-critical 29, snapshot before this cycle 12 To Do,12 In Progress,5 In Review. Remaining branch refresh was limited by tool-call budget; do not mark synchronized. No live payment, booking or meeting proof. See `dec13_core_followup` in LIVE_DELIVERY_STATE.json. Preserve source and historical snapshots.

---

## Immediate Operator & Owner Actions (2026-12-27T16:00Z)

1. **Forge Staging Operator (5 min):**
   - Set `SESSION_DOMAIN=null` in Forge API env (`usayd-api-staging.mavvix.com`) and mount first-party ingress (`USYD-814`).
   - Run `php artisan usayd:seed-pilot-catalog` on Forge API staging.
   - Run staging backup/restore rehearsal per `ops/STAGING_DEPLOY_AND_ROLLBACK_RUNBOOK.md`.
2. **Owner Approvals:** Review and sign off `USYD-809..813`, `USYD-65`, and VIDEO contract `USYD-93`.
3. **Optional Follow-up Engineering (Non-Blocking):** Alias exact legacy paths for `USYD-348` (`PUT /teachers/me/availability`), `USYD-367` (`POST /payments/checkout`), and `USYD-482` (bulk `POST /me/notifications/read`).
4. **Live Revisions at Checkpoint:** API `f65338e4e12fabffc17c94c0f875136d04e7a5f7` (OpenAPI `0.10.0`), Web `2ae0d7ba7777b09f349a4540cfcf4d53ff9339b9`.

---

## Final Operator & Owner Actions (2026-12-27T16:28Z — Current Checkpoint)

1. **URGENT — Rotate Exposed Credentials:** Rotate AWS IAM keys (`usayd-staging-s3`, `usayd-production-s3`) and LiveKit Cloud API key/secret previously shared in chat plaintext. Store replacements exclusively in Forge secret store; never put production AWS keys on staging.
2. **Forge Staging API (`3538206` — `a863e26350b9cebe1d0ce8b0319ef90600c9208f`):**
   - Add Forge scheduler cron: `* * * * * cd /home/forge/usayd-api-staging.mavvix.com && php artisan schedule:run >> /dev/null 2>&1` (PR `#96` tasks now registered).
   - Confirm Supervisor Redis queue worker (`usayd-staging-worker`) running.
   - Verify `AWS_PRIVATE_BUCKET=usayd-academy` (NOT `AWS_BUCKET`) and `AWS_PRIVATE_PREFIX=staging/`, then run `php artisan usayd:verify-staging-storage --object-roundtrip`.
   - Run staging backup & isolated restore drill per `ops/STAGING_DEPLOY_AND_ROLLBACK_RUNBOOK.md`.
3. **Forge First-Party Cookie Cutover (`USYD-814` — safe order):**
   - First set `NEXT_PUBLIC_API_BASE_URL=https://usayd-web-staging.mavvix.com` on Web (`3538212`, PR `#44` proxy already live @ `67a2559`) and rebuild.
   - **Then** set `SESSION_DOMAIN=null` on API (`3538206`), verify `SANCTUM_STATEFUL_DOMAINS=usayd-web-staging.mavvix.com` and `CORS_ALLOWED_ORIGINS=https://usayd-web-staging.mavvix.com`.
   - Run real browser login/refresh/logout + 15-step staging acceptance.
4. **Owner Decisions:** Complete `ops/OWNER_DECISION_REGISTER_CONSOLIDATED.md` (`USYD-809..813`, `USYD-65`, plus `USYD-93` VIDEO contract).
5. **Closed Engineering Items This Run:** `USYD-348` and `USYD-482` transitioned to `Done` (OpenAPI `0.11.0`, `61` ops); live Jira **`134` Done / `681` unresolved / `24` launch-critical unresolved**.

---

## Current Operator & Owner Actions (`2026-12-28T00:56Z` — Supersedes Older Lists)

**Already verified DONE (do NOT repeat):** `26/26` migrations, pilot catalog seed, Laravel scheduler (`schedule:list` + outbox `847.19 ms`), Redis `7.4.2` + Supervisor `worker-1278621` RUNNING, S3 `--object-roundtrip` PASS, host-only cookies live (no `Domain`), real Chromium staging auth E2E PASS (`register 201`, `login 200`, `me 200`, `403/403`, `logout 200` → `401`).

1. **URGENT — Rotate Exposed Keys:** Rotate AWS IAM keys (`usayd-staging-s3`, `usayd-production-s3`) and LiveKit API key/secret; store replacements strictly in Forge secret store.
2. **Forge Ops (`USYD-77`):** Confirm persistent Forge-managed cron for `schedule:run` (do NOT add duplicate crontab), run synthetic isolated queue job check (never flush/restart shared Redis), and execute non-destructive staging `mysqldump` + isolated restore drill.
3. **AWS Bucket Security (`USYD-71`):** Confirm bucket public-access block, lifecycle/retention policy, object-level cross-prefix IAM deny, and cleanup of `staging/_verification/`.
4. **LiveKit PoC (`USYD-811`, `USYD-93`, `USYD-361`):** After rotation & DPA confirmation, execute 2-adult synthetic session (`roomRecord: false`).
5. **Owner Decisions:** Sign off Arabic summary in [OWNER_DECISION_REGISTER_CONSOLIDATED.md](../ops/OWNER_DECISION_REGISTER_CONSOLIDATED.md) (`USYD-809..813`, `USYD-65`, `USYD-93`).
6. **Execution Matrix & Forecast:** Track all `28` release-related issues in [DEC30_RELEASE_EXECUTION_MATRIX.md](../ops/DEC30_RELEASE_EXECUTION_MATRIX.md).


