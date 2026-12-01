# Automated delivery and PR review — owner authorization 2026-12-01

The owner explicitly authorizes the delivery agent to review engineering changes, run CI, repair findings, request normal protected merges and update Jira without routine human PR approval. This supersedes earlier routine engineering approval requirements in this overlay; immutable source specifications remain unchanged. Product, legal, academic, financial, consent, content licensing and production activation decisions still need real evidence. No approval or test result may be fabricated.

## Automated engineering gate
- Exact current head/base, traceable task, complete diff inspection, green required CI, passing local deterministic review and no unresolved blocking findings. Fail closed on missing evidence. GitHub protected merge only; no admin bypass or direct protected-main push.
- Unattended Web merge is limited to same-repository application changes by authorized collaborators with all three actual successful workflows. Control-plane, tests and dependency changes require explicit automated delivery-agent verification and normal protected merge. Owner-reserved policy paths are blocked from unattended merge.
- Automated review is not a human approval or specialist signoff. A GitHub Ruleset that separately requires human review must be deliberately changed by the owner, not evaded.
- Local review uses no external AI key or external diff submission. Installed third-party apps remain separately administered. No modification of Flutter by full-stack delivery agent.
- No automatic sensitive production operation, secrets handling, purchases, deployment, data deletion or external policy approval inferred from a successful merge. Keep gated features disabled pending evidence.

## Verified evidence
Web PR #1 merged normally at bb755346805371ec9ac46ce37175cf642b6cda24 after exact-head Web CI 46625324517, local review 46625324533, and Automated Quality Gate V2 46625324591. Jira USYD-81 Done, comment 10143. Backend workflow and existing required rulesets remain intact; this document records owner scope, not an assertion that every repo has native unattended merge enabled.
