# Jira Cloud REST Integration — `usayd-delivery`

Direct Jira Cloud REST API v3 integration using Python 3 standard library only (`jira/jira_client.py`), used when the Jira Marketplace plugin is unavailable.

No credentials, API tokens, or email addresses are stored in this repository or printed by the client.

## 1. Environment Configuration

| Variable | Required | Purpose |
|---|---|---|
| `JIRA_BASE_URL` | Yes (or `JIRA_CLOUD_ID`) | Jira Cloud API gateway base URL (`https://api.atlassian.com/ex/jira/<cloud-id>`). |
| `JIRA_CLOUD_ID` | Optional | Atlassian Cloud ID metadata; also used as fallback for `JIRA_BASE_URL`. |
| `JIRA_SITE_URL` | Optional | Human-readable Jira site URL metadata (`https://<site>.atlassian.net`). |
| `JIRA_PROJECT_KEY` | Yes | Strictly enforced project scope (configured: `USYD`). |
| `USAYD_JIRA_AUTH_VAR_USERNAME` + `USAYD_JIRA_AUTH_VAR` | Yes (preferred) | Antigravity Network Secret Basic auth injected by the proxy. |
| `JIRA_EMAIL` + `JIRA_API_TOKEN` | Fallback | Local / external runner Basic auth fallback if proxy variables are absent. |

Verified non-secret environment coordinates (2026-12-27):

- `JIRA_BASE_URL`: `https://api.atlassian.com/ex/jira/2306e019-2419-422f-af79-2b2393eade27`
- `JIRA_SITE_URL`: `https://mykholy.atlassian.net`
- `JIRA_CLOUD_ID`: `2306e019-2419-422f-af79-2b2393eade27`
- `JIRA_PROJECT_KEY`: `USYD`

### Fresh Remote Sessions & Scheduled Automations

- Verified via `bash -lc 'python3 jira/jira_client.py verify --json'`: fresh remote login shells inherit the Antigravity Network Secret automatically (`"auth_source": "antigravity_network_secret"`, all endpoints HTTP `200`).
- External GitHub Actions runners (such as `.github/workflows/delivery-validation.yml`) do **not** route through the Antigravity network proxy. CI validation runs strictly offline tests (`test_jira_client.py`, `test_jira_import_scope.py`). Any future external scheduled automation running outside Antigravity must configure `JIRA_EMAIL` and `JIRA_API_TOKEN` (plus `JIRA_BASE_URL` and `JIRA_PROJECT_KEY`) as encrypted repository/environment secrets.

## 2. Reusable CLI Commands

Script: `jira/jira_client.py` (Python 3 stdlib only).

```bash
# 1. Verify authentication, project access, permissions, and JQL search (read-only)
python3 jira/jira_client.py verify
python3 jira/jira_client.py verify --json

# 2. List unresolved project issues via paginated POST /rest/api/3/search/jql
python3 jira/jira_client.py list --limit 10
python3 jira/jira_client.py list --status "In Review" --priority Highest --json
python3 jira/jira_client.py list --jql-extra 'labels = "api"' --max-pages 2

# 3. Inspect issue details, acceptance criteria hints, links, transitions, remote links
python3 jira/jira_client.py issue USYD-71
python3 jira/jira_client.py issue USYD-71 --json

# 4. List available workflow transitions
python3 jira/jira_client.py transitions USYD-71

# 5. Transition an issue (supports --expected-status precondition and --dry-run)
python3 jira/jira_client.py transition USYD-71 --to "In Review" --expected-status "In Progress" --dry-run
python3 jira/jira_client.py transition USYD-71 --transition-id 31 --comment "Note" --idempotency-key "note-v1" --dry-run

# 6. Add an ADF comment (supports --idempotency-key dedup and --dry-run)
python3 jira/jira_client.py comment USYD-71 --body "Check" --idempotency-key "check-v1" --dry-run

# 7. Link a GitHub PR URL idempotently via globalId
python3 jira/jira_client.py link-pr USYD-71 --url "https://github.com/mykholy/usayd-delivery/pull/33" --dry-run

# 8. Reuse or create one dedicated integration test Task (searches resolved issues too)
python3 jira/jira_client.py ensure-test-issue \
  --summary "[USYD-INT-TEST] Jira Cloud REST API Integration Verification" \
  --label "jira-integration-test" \
  --dry-run
```

## 3. Verified Connectivity Results — Phase 01 (2026-12-27, Read-Only)

| Endpoint | Method | HTTP Status | Result |
|---|---|---|---|
| `/rest/api/3/myself` | `GET` | `200` | Authenticated active Atlassian account (`Ahmed El-Kholy`, `accountId` present; email omitted) |
| `/rest/api/3/project/USYD` | `GET` | `200` | `id=10000`, `key=USYD`, `name=Usayd Platform`, `projectTypeKey=software`, `simplified=True` |
| `/rest/api/3/mypermissions?projectKey=USYD&permissions=...` | `GET` | `200` | `BROWSE_PROJECTS=True`, `EDIT_ISSUES=True`, `TRANSITION_ISSUES=True`, `ADD_COMMENTS=True`, `CREATE_ISSUES=True`, `LINK_ISSUES=True` |
| `/rest/api/3/search/jql` (paginated, `maxResults=100`) | `POST` | `200` (all 8 pages) | `717` unresolved issues returned (`isLast=True` on page 8) |
| `/rest/api/3/issue/USYD-71` | `GET` | `200` | Retrieved metadata, labels, parent `USYD-1`, ADF description, and acceptance hints |
| `/rest/api/3/issue/USYD-71/transitions` | `GET` | `200` | 4 transitions: `11: To Do`, `21: In Progress`, `31: In Review`, `41: Done` |
| `/rest/api/3/issue/USYD-71/remotelink` | `GET` | `200` | 0 existing remote links |

### Unresolved Project Issues Breakdown (`project = USYD AND resolution IS EMPTY`)

- **Total unresolved issues**: `717` (8 paginated `POST /rest/api/3/search/jql` pages using `nextPageToken`)
- **By status**: `To Do`: `661`, `In Progress`: `44`, `In Review`: `12`
- **By priority**: `Highest`: `5`, `High`: `586`, `Medium`: `126`
- **By issue type**: `Story`: `581`, `Task`: `85`, `Epic`: `33`, `Subtask`: `18`
- **Issues with dependency links (`issuelinks`)**: `572`

### Highest-Priority Unresolved Sample Issues

| Key | Status | Type | Summary |
|---|---|---|---|
| `USYD-71` | In Review | Task | `[USYD-T0032] Storage privacy and signed links` |
| `USYD-77` | In Review | Task | `[USYD-T0034] Staging deploy & reversible migration protocol` |
| `USYD-78` | In Review | Task | `[USYD-T0035] Documentation, operational bootstrap & ADRs` |
| `USYD-80` | In Review | Task | `[USYD-T0037] Cross-repo compatibility and published contracts` |
| `USYD-814` | In Progress | Task | `Launch blocker: first-party staging Web/API ingress and host-only session boundary` |

## 4. Controlled Live Write Verification — Phase 02 (2026-12-27)

Executed strictly against a single dedicated test Task (`USYD-815`, label `jira-integration-test`). Zero unrelated `USYD` issues were modified.

| Step | Action | HTTP Status | Observed Result |
|---|---|---|---|
| 1 | `ensure-test-issue` (create) | `201` | Created `USYD-815` (`id=10873`, Task) |
| 2 | `ensure-test-issue` (reuse check) | `200` | `reused=true`, `created=false`, `issue_key=USYD-815` (no duplicate) |
| 3 | `comment --idempotency-key usayd-pr33-phase02-verify-v1` | `201` | Created comment `id=10699` |
| 4 | `comment` repeat (same idempotency key) | `200` | `skipped=true`, `reason=idempotency_key_exists`, `existing_comment_id=10699` (no duplicate) |
| 5 | `link-pr` PR #33 (`globalId=github-pr:...`) | `201` | Created remote link `id=10000` |
| 6 | `link-pr` repeat (same `globalId`) | `200` | Upserted remote link `id=10000` (count remained `1`) |
| 7 | `transition --to "In Progress" --expected-status "To Do"` | `204` | Moved `To Do` → `In Progress` (`id=21`) |
| 8 | `transition --to "In Progress"` (repeat) | `200` | `skipped=true`, `reason=already_in_target_status` |
| 9 | `transition --to "In Review" --expected-status "In Progress"` | `204` | Moved `In Progress` → `In Review` (`id=31`) |
| 10 | `transition --to "Done" --expected-status "In Review"` | `204` | Moved `In Review` → `Done` (`id=41`) |
| 11 | Readback `issue USYD-815 --json` | `200` / `200` / `200` | Final status `Done`, `remote_links_count=1` |
| 12 | Backlog check `list --json` | `200` (8 pages) | Total unresolved issues unchanged at `717` |

## 5. Safety, Hardening, and Error Handling

- **Credential protection**:
  - `JiraConfig.username` and `JiraConfig.secret` use `field(repr=False)`.
  - `JiraConfig.redact()` strips the secret, username (`@` or length >= 4), full `Authorization` header, its Base64 payload, and any `Basic`/`Bearer` token patterns from error messages.
  - `_strip_email_addresses()` removes `emailAddress` keys from comment write responses before CLI output.
- **Project isolation**:
  - `validate_issue_key()` rejects any key outside `^USYD-[0-9]+$` before network calls.
  - `validate_jql_extra()` enforces balanced parentheses and blocks unquoted `project` / `ORDER BY` clauses.
  - `list_unresolved()` validates every returned issue key belongs to `JIRA_PROJECT_KEY` and detects repeated `nextPageToken` pagination loops.
- **Non-idempotent write retry safety**:
  - `request()` defaults `POST`/`PATCH` to `idempotent=False`: **never** retries on `500`/`502`/`503`/`504`, timeouts, or connection errors so ambiguous failures cannot duplicate comments, create duplicate issues, or cause unintended transitions.
  - Only explicitly idempotent `POST` endpoints retry `5xx`/network errors: `POST /rest/api/3/search/jql` (read-only) and `POST /rest/api/3/issue/{key}/remotelink` (upserted by deterministic `globalId`).
  - HTTP `429` (rejected pre-execution by the gateway) is retried honoring numeric `Retry-After` (capped at 60s).
- **Application-level idempotency**:
  - `comment --idempotency-key <key>` appends `[idempotency:<key>]` and checks existing paginated comments before posting.
  - `transition --expected-status <status>` enforces a current-status precondition and skips `POST /transitions` when the issue is already in the target status.
  - `ensure-test-issue` searches across both open and resolved issues by label to prevent duplicate test issues.

| Condition | Exception | Exit Code | Retry Policy |
|---|---|---|---|
| HTTP `401` | `JiraAuthError` | `2` | Fail immediately (no retry) |
| HTTP `403` | `JiraPermissionError` | `3` | Fail immediately (no retry) |
| HTTP `404` | `JiraNotFoundError` | `4` | Fail immediately (no retry) |
| HTTP `429` | `JiraRateLimitError` | `5` | Retry with `Retry-After` (capped at 60s) or exponential backoff |
| HTTP `500`/`502`/`503`/`504` | `JiraServerError` | `6` | Retry **only** if `idempotent=True`; fail immediately for non-idempotent writes |
| Network / timeout (`URLError`) | `JiraNetworkError` | `6` | Retry **only** if `idempotent=True`; fail immediately for non-idempotent writes |
| Invalid args / cross-project key / precondition mismatch | `ValueError` | `1` | Fail immediately before mutation |

## 6. Offline Tests & CI

Offline unit tests live in `jira/test_jira_client.py` (24 tests, zero network calls) and run automatically in `.github/workflows/delivery-validation.yml`:

```bash
python3 -m unittest discover -s jira -p test_jira_client.py -v
python3 -m unittest discover -s jira -p test_jira_import_scope.py
python3 -m unittest discover -s automation -p test_source_integrity.py
python3 automation/preflight.py
python3 automation/verify_live_overlay.py
```

## 7. Remaining Blockers

- **Jira API connectivity, permissions, and live write verification**: None. All read and controlled write paths succeeded with expected HTTP responses and zero backlog impact.
- **External GitHub Actions Jira credentials**: Not required for offline CI validation; must be provisioned as repository secrets (`JIRA_EMAIL`/`JIRA_API_TOKEN`) only if an external GitHub Actions workflow needs live Jira access outside the Antigravity proxy.
