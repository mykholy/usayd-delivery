# Week-one core launch — owner priority 2026-12-09

Target: 16 December 2026 (stretch), with Dec 31 fallback. The owner prioritizes a complete actual learner journey: registration → approved plan/teacher → schedule/hold → quote/confirmed payment → active subscription/credits → upcoming lessons → secure meeting join → teacher attendance/report → learner reads published report. Do not replace end-to-end acceptance with UI fixture success. Keep all original backlog and dependencies. No changes to Flutter by full-stack lane.

## Smallest launch slice
Adult-only, one approved market, one approved package and verified teacher pool. One approved payment provider and one approved meeting mode (external meeting if vendor/privacy and secure access acceptance permit; otherwise provider PoC). No recording, minors, AI coach, competitions, payroll or broad market expansion. No manual fake paid activation, redirect-as-payment, hardcoded prices, guessed grading, or exposed meeting links. If actual payment/legal/vendor gates fail, ship only approved controlled unpaid pilot; no paid ads for unavailable purchase flow.

## Parallel workstreams (existing Jira, not duplicate tickets)
| Lane | Initial tickets | Dependency and acceptance |
|---|---|---|
| IAM/profile | USYD-80/84/88/112/336/337/338/528 | signed producer/consumer baseline, real browser session, recovery and permission tests |
| Catalog and teachers | USYD-87/89/90/344/345/346/347/348/406/407 | approved market, real program/price, verified teachers, scoped admin setup |
| Subscription & payment | USYD-99/366/367/368/389/411/412/771/564 | immutable quote, approved provider, signed webhook, replay-safe activation, credit ledger and own-data view |
| Booking/time | USYD-91/92/357/358/415/485/538/600 | UTC/DST, transactional teacher lock, credits and hold expiry, own-data schedule |
| Learner/teacher surfaces | USYD-531/539/569/572 | real authenticated data, next lesson, timezones, own/assigned scope |
| Classroom | USYD-93/360/361/364/540/573 | authorized provider join, window and capability checks, failure/reconnect; no recorded media |
| Attendance/report | USYD-95/362/363/574/541 | provider evidence and human review, report version/publish, learner reads only published own report |
| E2E/release | USYD-64/77/709/712/713/714/809/811/812/813 | deployed revision, actual end-to-end journey, legal/provider/finance/support evidence and rollback |

## Execution policy
Work on independent branch diffs in parallel, one task per PR; create only actual code/tests or reviewable contract work, not placeholder PRs. Draft integration candidates may be prepared before upstream approval but do not activate endpoints, change schema, bypass rulesets or merge sensitive changes without required approvals. Reconcile conflicts deliberately; required exact-head CI and independent review before normal protected merges. Track Jira status only by evidence; do not hide blocked dependencies. Prioritize real vertical slice over more general shared UI polish. Inspect actual latest state every cycle; expand in batches of independent tasks rather than aiming for 100 open PRs regardless of readiness.

## 9 Dec first batch
API #57 USYD-92 UTC overlap; #58 USYD-99 canonical subscription graph; #59 USYD-95 bounded attendance union. Exact initial API CI, security and independent review all passed. Draft candidates only; no real runtime connection. Web #29 USYD-564 subscription summary, #30 USYD-539 dual-timezone lesson detail, #31 USYD-574 report fields; initial quality/independent passed, E2E pending at checkpoint. All six Jira statuses moved to In Progress and comments 10462–10467. No live purchase, appointment, meeting or report proven yet. Web #28 prior regression 136 passed/4 failed due to two noindex tags on notFound(); test corrected to verify every robots directive, fresh CI pending.

API #60 USYD-361 added explicit server-configured join window, no authorization or token issued. Web #32 USYD-541 added published-report presentation and awaiting/denied boundary tests. All 8 Jira tickets now In Progress, additional comments 10468–10470. Initial Web #29–31 CI passed. API #60 and Web #32 final CI pending at checkpoint. Existing API #57–59 CI remains green. Web #28 fixed-head CI passed. No deployed end-to-end acceptance.

## Milestone checkpoints (targets, not commitments)
Day 1–2 contract/identity/market and review candidates; day 2–4 actual schema/service and HTTP slice after approvals, UI components in parallel; day 4–5 integrated payment/hold/schedule and verified teacher assignment; day 5–6 join and report; day 7 full deployed E2E, security, rollback and go/no-go. Evidence required for actual payment, real schedule, meeting and teacher report. If gates remain pending, report precisely which steps work and which do not.


## 9 Dec core journey — second batch
API #57/#59 and Web #29 merged; exact heads and current main recorded in `dec09_core_journey` in both live overlays. New API #61 quote arithmetic, Web #33 agenda, Web #34 quote review opened as drafts; USYD-411/537/632 moved to In Progress, comments 10471–10475. Remaining candidates require current-base checks and approval boundaries. No live end-to-end acceptance. The older S00–S03 scoped snapshot is unchanged; core journey tickets are recorded separately.


9 Dec later checkpoint: API #60 join timing and Web #33 schedule agenda also merged after exact-head green CI; current API main 443aded and Web main efe6b43, post-merge runs 48316756802 / 48316774292 in progress. API #61 and #58 previously green; require current-base CI. Web #34 155 passed/1 existing document-title failure; unchanged rerun requested. Jira comments 10476–10481. Scope remains components and domain rules, no real paid flow, meeting or report proven.


## 9 Dec application integration batch
Web #30 and #31 merged normally (1c86a2a, 00900c4), required checks green; last Web main CI in progress, API main 443aded CI/security green. API #62–66 created as draft Application queries/actions (scope, booking transaction port, report writer), all five API CI/security/independent green including booking fix b0de20b. No actual database adapter, HTTP route, transactional MySQL test or production activation. Web #35 stacked on #11 adds interactive login and own profile verification, unmounted; lint corrected a74d444, governance denies non-main target, retarget after independent IAM approval. Web #32/34 resynchronized; fresh CI required. Five Jira transitioned In Progress, comments 10482–10496. Hourly automation prompt updated toward Dec16 stretch end-to-end and independent batches, not guaranteed. Dec 9 core overlay updated separately from original scoped foundation. Remaining actual release gates unchanged.


## 11 Dec — closed-login staging regression checkpoint
Web #36 (USYD-119) amended in place: commits `4b59c5bd8bb76367c1041dd1ca3198d2d9b6e721` and `a288f41da0a7b271c4c5a8ee104f77eac81bd1c3`. Static GET verifier now rejects contradictory robots directives, directly hidden status notices and additional editable field types; regression fixtures added. [Exact-head Web CI](https://github.com/mykholy/usayd-web/actions/runs/48768251533) and [independent review](https://github.com/mykholy/usayd-web/actions/runs/48768251438) in progress at checkpoint; [quality gate](https://github.com/mykholy/usayd-web/actions/runs/48768251455) passed. Jira USYD-119 comment 10503; remains In Progress. This is a staging smoke improvement, not authentication, immutable deployment or core E2E acceptance. No production changes. Existing S00–S03 counts unchanged. Core journey gates remain open.

11 Dec booking query checkpoint: API #63 (USYD-357) amended in place, commits `9ba47279ea5703681cbc694909a23d871f996df8` and `8535899397b055d81fd9df7ed3d8eb2ed6c43dec`; Application reader rejects non-list and duplicate booking projections, tests cover both and empty result. [Exact-head API CI](https://github.com/mykholy/usayd-api/actions/runs/48768523024), [security](https://github.com/mykholy/usayd-api/actions/runs/48768523145) and [review](https://github.com/mykholy/usayd-api/actions/runs/48768523270) in progress at checkpoint. Jira USYD-357 comment 10504, remains In Progress; PR draft pending scoped MySQL/HTTP integration and independent approval. Review endpoint failed; no review approval or E2E acceptance inferred. Web #36 independent review now passed; Web CI pending. Delivery validation on prior checkpoint e723e3a passed (48768350997). No new runtime endpoints, schema, Flutter or production changes.
