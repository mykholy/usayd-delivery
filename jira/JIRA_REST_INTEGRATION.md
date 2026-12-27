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
| `JIRA_EMAIL` + `JIRA_API_TOKEN` | Fallback | Local Basic auth fallback if proxy variables are not present. |

Verified non-secret environment coordinates (2026-12-27):

- `JIRA_BASE_URL`: `https://api.atlassian.com/ex/jira/2306e019-2419-422f-af79-2b2393eade27`
- `JIRA_SITE_URL`: `https://mykholy.atlassian.net`
- `JIRA_CLOUD_ID`: `2306e019-2419-422f-af79-2b2393eade27`
- `JIRA_PROJECT_KEY`: `USYD`

## 2. Reusable CLI Commands

Script: `jira/jira_client.py` (Python 3 stdlib only).

```bash
# 1. Verify authentication, project access, permissions, and JQL search (read-only)
python3 jira/jira_client.py verify
python3 jira/jira_client.py verify --json

# 2. List unresolved project issues via paginated POST /rest/api/3/search/jql
python3 jira/jira_client.py list --limit 10
python3 jira/jira_client.py list --status "In Review" --priority Highest --json
python3 jira/jira_client.py list --max-pages 2

# 3. Inspect issue details, acceptance criteria hints, links, transitions, remote links
python3 jira/jira_client.py issue USYD-71
python3 jira/jira_client.py issue USYD-71 --json

# 4. List available workflow transitions
python3 jira/jira_client.py transitions USYD-71

# 5. Transition an issue (always preview with --dry-run first)
python3 jira/jira_client.py transition USYD-71 --to "In Review" --dry-run
python3 jira/jira_client.py transition USYD-71 --transition-id 31 --comment "Optional note" --dry-run

# 6. Add an ADF comment (supports --body or --body-file)
python3 jira/jira_client.py comment USYD-71 --body "Dry-run connectivity check" --dry-run

# 7. Link a GitHub PR URL idempotently via globalId
python3 jira/jira_client.py link-pr USYD-71 --url "https://github.com/mykholy/usayd-delivery/pull/1" --dry-run
```

## 3. Verified Connectivity Results (2026-12-27)

All checks below ran live against the configured `USYD` project with zero Jira issue mutations (no statuses transitioned, no comments posted, no remote links created).

### HTTP Endpoint Verification

| Endpoint | Method | HTTP Status | Result |
|---|---|---|---|
| `/rest/api/3/myself` | `GET` | `200` | Authenticated active Atlassian account (`Ahmed El-Kholy`, `accountId` present; email omitted) |
| `/rest/api/3/project/USYD` | `GET` | `200` | `id=10000`, `key=USYD`, `name=Usayd Platform`, `projectTypeKey=software`, `simplified=True` |
| `/rest/api/3/mypermissions?projectKey=USYD&permissions=...` | `GET` | `200` | `BROWSE_PROJECTS=True`, `EDIT_ISSUES=True`, `TRANSITION_ISSUES=True`, `ADD_COMMENTS=True`, `CREATE_ISSUES=True`, `LINK_ISSUES=True` |
| `/rest/api/3/search/jql` (paginated, `maxResults=100`) | `POST` | `200` (all 8 pages) | 717 unresolved issues returned (`isLast=True` on page 8) |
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

### Dry-Run Write Verification (Zero Mutations Executed)

- `transition USYD-71 --to "In Review" --dry-run`: resolved transition `id=31` (`In Review -> In Review`) via read-only `GET /transitions`; no `POST` sent.
- `comment USYD-71 --body "Dry-run connectivity check" --dry-run`: built valid ADF v1 payload for `POST /rest/api/3/issue/USYD-71/comment`; no `POST` sent.
- `link-pr USYD-71 --url "https://github.com/mykholy/usayd-delivery/pull/1" --dry-run`: built idempotent `globalId` payload (`github-pr:<url>`) for `POST /rest/api/3/issue/USYD-71/remotelink`; no `POST` sent.

## 4. Safety, Scope Guardrails, and Error Handling

- **Project scope enforcement**: `validate_issue_key()` rejects any issue key outside `JIRA_PROJECT_KEY` (`^USYD-[0-9]+$`) before making network calls. `list_unresolved()` always prefixes JQL with `project = <JIRA_PROJECT_KEY> AND resolution IS EMPTY`.
- **Credential redaction**: Secrets, email usernames, and Base64 `Authorization` values are stripped from exception text before raising or printing.
- **HTTP error mapping and exit codes**:

| Condition | Exception | Exit Code | Retry Policy |
|---|---|---|---|
| HTTP `401` | `JiraAuthError` | `2` | Fail immediately (no retry) |
| HTTP `403` | `JiraPermissionError` | `3` | Fail immediately (no retry) |
| HTTP `404` | `JiraNotFoundError` | `4` | Fail immediately (no retry) |
| HTTP `429` | `JiraRateLimitError` | `5` | Retry with `Retry-After` (capped at 60s) or exponential backoff (max 3 retries) |
| HTTP `500`/`502`/`503`/`504` | `JiraServerError` | `6` | Retry with exponential backoff (max 3 retries) |
| Network / timeout (`URLError`) | `JiraNetworkError` | `6` | Retry with exponential backoff (max 3 retries) |
| Invalid args / cross-project key | `ValueError` | `1` | Fail immediately before network |

- **Idempotent PR linking**: Uses `globalId: "github-pr:<url>"` so repeated link updates target the same remote link entry.
- **Empty responses**: HTTP `204 No Content` and empty bodies are handled cleanly and return `{}`.

## 5. Offline Tests & CI

Offline unit tests live in `jira/test_jira_client.py` (16 tests, zero network calls) and run automatically in `.github/workflows/delivery-validation.yml`:

```bash
python3 -m unittest discover -s jira -p test_jira_client.py -v
python3 -m unittest discover -s jira -p test_jira_import_scope.py
python3 -m unittest discover -s automation -p test_source_integrity.py
python3 automation/preflight.py
python3 automation/verify_live_overlay.py
```

Verified on 2026-12-27: all 16 tests in `test_jira_client.py`, 10 tests in `test_jira_import_scope.py`, 5 tests in `test_source_integrity.py`, `preflight.py` (707 tickets, 33 epics, 1183 source files intact), and `verify_live_overlay.py` (62 mapped live issues, 169 screens × 4 links) passed.

## 6. Remaining Blockers

- **Jira API connectivity & permissions**: None. Auth, project access, permissions, paginated search, issue details, transitions, and remote-link reads all returned HTTP `200`.
- **Write-path verification**: Intentionally executed in `--dry-run` mode only to preserve live issue state during bootstrap. Real transitions, comments, and PR remote links should be triggered only for explicitly authorized ticket actions.
