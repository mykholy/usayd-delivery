# Staging operational evidence record

[USYD-78](https://mykholy.atlassian.net/browse/USYD-78) · Companion to the [cross-team runbook](CROSS_TEAM_OPERATIONS_RUNBOOK.md) and the [API release protocol](https://github.com/mykholy/usayd-api/blob/main/docs/operations/RELEASE_PROTOCOL.md).

Use one record per candidate. This is a blank record, not an approval or evidence that a rehearsal ran. Routine staging deployments continue automatically after normal merges; do not trigger a second deploy just to fill this record.

## 1. Identify the running release

| Evidence field | Record |
|---|---|
| Candidate | UTC date and time; API and Web repository, full expected commit SHAs, and exact-commit CI links |
| Staging identity | Full observed SHA for each service and a successful deployment record or trusted active-release metadata for that same environment |
| Prior known-good release | SHA or digest and protected reference for the release the operator would restore |
| Public smoke | Command, UTC time, exit code, and API/Web checkpoint totals; note any deviation from the canonical tool |
| Authenticated journey | Link to sanitized browser evidence with actual backend and synthetic accounts, or record Not run; see [USYD-112](https://mykholy.atlassian.net/browse/USYD-112) |

A missing SHA is **Unverified**. A different SHA is **Mismatch**. Neither can be promoted to a pass using a green CI run or an HTTP 200. If the automatic deploy is still pending, record that and recheck its result. Do not overwrite the last known-good release.

## 2. Separate the two recovery proofs

Use an isolated disposable environment with synthetic data only. Record the operator and a different authorized checker. Do not copy production data or credentials, use a shared staging database as the restore target, change infrastructure, or start a real rollback under this checklist.

| Rehearsal | Evidence required |
|---|---|
| Data restore (backup proof) | Protected reference to an artifact produced by the relevant approved backup process, its recovery point, disposable target confirmation, start/end time, restore exit result, and a sanitized invariant or checksum proving the recovered data is usable. The process may back up an isolated synthetic source; no production data is needed. Include an object round trip only if private objects are in scope. |
| Fixture-only practice | Record whether the operator completed the steps using a seeded fixture that did not go through the backup process. Mark backup proof Not run, even when the practice succeeds. |
| Application rollback | Candidate artifact, prior artifact actually selected, schema and worker compatibility result, restoration duration, and smoke after the switch back. No reverse migration without its own tested data-preservation and approval. |
| Recovery limits | Owner-approved RPO/RTO and measured outcome, or record Not set. No rehearsal can be called accepted against targets that were not set. |
| Failure handling | Stop reason, failed checkpoint and owner of the next action. A backup existing without a restore, a fixture-only practice, or a previous SHA listed without switching back is not evidence that the relevant gate passed. |

Keep logs, signed URLs, credentials, account data and receipts out of GitHub and Jira comments. Link only a protected, sanitized evidence record where the operator and checker are authorized to see it.

## 3. Record decisions separately

- **USYD-77:** Record observed revision, smoke, data restore, and application rollback separately. Public smoke does not close the recovery work.
- **USYD-78:** Record the named operator, independent checker, UTC date, scoped decision and evidence reference. An unassigned role stays unassigned until the owner appoints someone.
- **USYD-64:** Keep coordinated acceptance open until the approved scope has its own evidence. This record does not authorize production, payments, recording, or changes to Flutter.
