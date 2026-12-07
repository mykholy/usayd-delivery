# December launch target — owner direction 2026-12-07

Owner requests launch before 2027-01-01 and autonomous AI-assisted delivery. Target is 2026-12-31 (Cairo). This is a stretch goal, not a promised release or approval of unsafe activation. Latest known Jira 79/780 non-Epic Done, 701 outstanding; original 91 candidate groups are not dated sprint commitments. Completing all 701 by Dec 31 would require roughly 29 accepted tasks/day across all lanes without scope growth. Do not equate an AI-generated diff with accepted delivery.

## Initial launch-critical Jira filter
`project = USYD AND labels = launch-dec2026-critical`
26 verified initial tickets: USYD-64/65/71/77/80/84/88/89/90/92/99/112/119/337/338/344/345/406/407/514/528/809/810/811/812/813. This is a seed dependency/acceptance set, not complete MVP backlog. Preserve every original label, dependency, and status. Expand from exact module and screen dependencies as reviewed. No automatic scope deletion or false Done.

## Target milestones (not commitments)
- Dec 7–12: reconcile IAM and public catalogue contracts, approved publication/market boundary, actual login/CSRF/MFA with isolated proof, programs/markets read APIs, marketing screen; parallel recovery rehearsal and release artifacts. USYD-112/84/337/338/528, 89/344/345/406/407/514, 64/71/77/80/119.
- Dec 13–19: smallest real adult learner/teacher and admin journeys, authorized teacher/profile management, approved program catalog, availability and booking state transitions with contention/timezone tests. USYD-88/90/92 and dependent endpoint/screen tickets.
- Dec 20–26: end-to-end lesson workflow, attendance/progress and supervised scheduling; commercial checkout only when USYD-812 and merchant/webhook validation pass; LiveKit only after USYD-811. Otherwise operate only approved no-payment/no-recording controlled pilot with existing approved external lesson links if privacy/vendor assessment permits. No fabricated payment or lesson state.
- Dec 27–31: code freeze, actual deployed hashes, cross-client tests, accessibility, vulnerability and recovery evidence, specialist approvals and explicit release decision. If gates fail, ship only permitted non-indexed preview/internal synthetic demo; never claim public paid platform is live.

## MVP boundary
Proposed adult-only Egypt limited pilot first, only if legal/market/consent approval and real authentication/authorization/recovery are present. Saudi/GCC expansion, minor enrollment, public paid checkout, recordings, AI coach, competitions, payroll automation, advanced gamification, full offline corpus and wider market/localization scope remain in backlog and are not implicitly cancelled. Payment and video can join the December release if all applicable gates pass; no new release activation inferred. Owner-delegated prices remain editable development defaults. Existing Qatar/GCC directions and legal obligations remain unchanged. Flutter is coordinated with separate developer; no changes by full-stack agent.

## Autonomous cycle
Read live Jira and exact current GitHub head first, select actionable critical path with prerequisite evidence, write actual code + tests, focused PR, normal protected merge for authorized low-risk changes, update Jira and Delivery after evidence. Independent approval remains required for sensitive IAM/minors/payments/schema/deployment and external specialist decisions. Do not self-approve, force-push main, broaden secrets/IAM or run production restores. Do not create duplicate work if another agent is active. Reprioritize blockers rather than repeating unchanged reports. Owner may review the filter. Hourly task configured separately through ChatGPT; no guarantee of execution between runs or of all tool access in every scheduled run.

## Explicit Go/No-Go gates
USYD-809 legal/market/minor/privacy; USYD-810 exact licensed corpus for reader and relevant academic features; USYD-811 actual LiveKit vendor/privacy evidence; USYD-812 pricing/renewal/refund/merchant evidence; USYD-813 safeguarding/support; USYD-64/71/77/80 coordinated deployed acceptance, storage IAM/retention, restore/rollback, contract; actual auth integration and independent review. Do not require approval for features genuinely excluded from a limited pilot, but never exclude a gate for behavior actually enabled. No launch on unverified evidence.
