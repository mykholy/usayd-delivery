#!/usr/bin/env python3
"""Reusable Jira Cloud REST API v3 client for usayd-delivery.

Uses Python standard library only and reads configuration from the environment.
Authentication is compatible with the Antigravity Network Secret proxy
(USAYD_JIRA_AUTH_VAR_USERNAME / USAYD_JIRA_AUTH_VAR) and falls back to
JIRA_EMAIL / JIRA_API_TOKEN. Secrets are never logged, printed, or embedded
in exceptions.

Examples:
    python3 jira/jira_client.py verify
    python3 jira/jira_client.py list --limit 10
    python3 jira/jira_client.py issue USYD-71
    python3 jira/jira_client.py transitions USYD-71
    python3 jira/jira_client.py transition USYD-71 --to "In Review" --expected-status "In Progress" --dry-run
    python3 jira/jira_client.py comment USYD-71 --body "Check" --idempotency-key "check-v1" --dry-run
    python3 jira/jira_client.py link-pr USYD-71 --url "https://github.com/mykholy/usayd-delivery/pull/33" --dry-run
    python3 jira/jira_client.py ensure-test-issue --summary "[USYD-INT-TEST] Jira Cloud REST API Integration Verification" --dry-run
"""

from __future__ import annotations

import argparse
import base64
from collections import Counter
from dataclasses import dataclass, field
import json
import os
from pathlib import Path
import re
import sys
import time
from typing import Any, Callable
import urllib.error
import urllib.parse
import urllib.request

DEFAULT_PERMISSIONS = (
    "BROWSE_PROJECTS",
    "EDIT_ISSUES",
    "TRANSITION_ISSUES",
    "ADD_COMMENTS",
    "CREATE_ISSUES",
    "LINK_ISSUES",
)

DEFAULT_LIST_FIELDS = (
    "summary",
    "status",
    "priority",
    "issuetype",
    "issuelinks",
    "labels",
    "assignee",
    "description",
    "parent",
)

IDEMPOTENT_HTTP_METHODS = frozenset({"GET", "HEAD", "PUT", "DELETE", "OPTIONS"})
RETRYABLE_HTTP_CODES = frozenset({429, 500, 502, 503, 504})
MAX_RETRY_AFTER_SECONDS = 60.0
PROJECT_KEY_RE = re.compile(r"^[A-Z][A-Z0-9_]*$")
IDEMPOTENCY_KEY_RE = re.compile(r"^[A-Za-z0-9._:-]{1,128}$")
LABEL_RE = re.compile(r"^[A-Za-z0-9._:-]{1,255}$")
AUTH_HEADER_VALUE_RE = re.compile(r"(?i)\b(Basic|Bearer)\s+[A-Za-z0-9._~+/=-]{8,}")
FORBIDDEN_JQL_RE = re.compile(r"\b(?:project|order\s+by)\b", re.IGNORECASE)
DEFAULT_TIMEOUT_SECONDS = 30.0
MAX_ERROR_BODY_LEN = 500
DEFAULT_TEST_ISSUE_LABEL = "jira-integration-test"
DEFAULT_TEST_ISSUE_DESC = (
    "Dedicated single integration test issue for verifying Jira Cloud REST API v3 "
    "comment creation, PR remote linking, and workflow transitions within USYD. "
    "Do not duplicate; reuse this issue by label."
)


class JiraApiError(RuntimeError):
    """Base error for Jira Cloud REST API failures."""

    exit_code = 1

    def __init__(
        self,
        status_code: int | None,
        method: str,
        path: str,
        message: str,
    ) -> None:
        self.status_code = status_code
        self.method = method
        self.path = path
        self.message = message
        code_label = f"HTTP {status_code}" if status_code is not None else "NETWORK"
        super().__init__(f"{method} {path}: {code_label}: {message}")


class JiraAuthError(JiraApiError):
    """Raised on HTTP 401 authentication failure."""

    exit_code = 2


class JiraPermissionError(JiraApiError):
    """Raised on HTTP 403 authorization failure."""

    exit_code = 3


class JiraNotFoundError(JiraApiError):
    """Raised on HTTP 404 resource not found."""

    exit_code = 4


class JiraRateLimitError(JiraApiError):
    """Raised when HTTP 429 retries are exhausted."""

    exit_code = 5


class JiraServerError(JiraApiError):
    """Raised when HTTP 5xx fails or retries are exhausted."""

    exit_code = 6


class JiraNetworkError(JiraApiError):
    """Raised when network/timeout fails or retries are exhausted."""

    exit_code = 6


@dataclass(frozen=True)
class JiraConfig:
    """Validated runtime configuration for Jira Cloud REST API calls."""

    base_url: str
    project_key: str
    username: str = field(repr=False)
    secret: str = field(repr=False)
    site_url: str = ""
    cloud_id: str = ""
    auth_source: str = "basic_api_token"

    @classmethod
    def from_env(cls, env: dict[str, str] | None = None) -> "JiraConfig":
        source = os.environ if env is None else env
        cloud_id = source.get("JIRA_CLOUD_ID", "").strip()
        site_url = source.get("JIRA_SITE_URL", "").strip().rstrip("/")
        base_url = source.get("JIRA_BASE_URL", "").strip().rstrip("/")
        if not base_url and cloud_id:
            base_url = f"https://api.atlassian.com/ex/jira/{cloud_id}"
        if not base_url:
            raise ValueError(
                "Missing Jira base URL: set JIRA_BASE_URL (or JIRA_CLOUD_ID)."
            )
        parsed = urllib.parse.urlparse(base_url)
        if parsed.scheme != "https" or not parsed.netloc:
            raise ValueError("JIRA_BASE_URL must be a valid https:// URL.")

        project_key = source.get("JIRA_PROJECT_KEY", "").strip().upper()
        if not project_key or not PROJECT_KEY_RE.fullmatch(project_key):
            raise ValueError(
                "Missing or invalid JIRA_PROJECT_KEY (expected uppercase project key like USYD)."
            )

        proxy_user = source.get("USAYD_JIRA_AUTH_VAR_USERNAME", "").strip()
        proxy_secret = source.get("USAYD_JIRA_AUTH_VAR", "").strip()
        if proxy_user and proxy_secret:
            username, secret = proxy_user, proxy_secret
            auth_source = "antigravity_network_secret"
        else:
            username = source.get("JIRA_EMAIL", "").strip()
            secret = source.get("JIRA_API_TOKEN", "").strip()
            auth_source = "basic_api_token"
            if not username or not secret:
                raise ValueError(
                    "Missing Jira credentials: configure USAYD_JIRA_AUTH_VAR_USERNAME/"
                    "USAYD_JIRA_AUTH_VAR (Antigravity Network Secret) or "
                    "JIRA_EMAIL/JIRA_API_TOKEN."
                )

        return cls(
            base_url=base_url,
            project_key=project_key,
            username=username,
            secret=secret,
            site_url=site_url,
            cloud_id=cloud_id,
            auth_source=auth_source,
        )

    def authorization_header(self) -> str:
        raw = f"{self.username}:{self.secret}".encode("utf-8")
        return "Basic " + base64.b64encode(raw).decode("ascii")

    def redact(self, text: str) -> str:
        """Strip any accidental credential occurrences from error text."""
        sanitized = text
        auth_val = self.authorization_header()
        sanitized = sanitized.replace(auth_val, "Basic [REDACTED]")
        token_b64 = auth_val.split(" ", 1)[1]
        if token_b64:
            sanitized = sanitized.replace(token_b64, "[REDACTED]")
        if self.secret:
            sanitized = sanitized.replace(self.secret, "[REDACTED]")
        if self.username and ("@" in self.username or len(self.username) >= 4):
            sanitized = sanitized.replace(self.username, "[REDACTED]")
        sanitized = AUTH_HEADER_VALUE_RE.sub(r"\1 [REDACTED]", sanitized)
        return sanitized


def validate_issue_key(issue_key: str, project_key: str) -> str:
    """Validate that an issue key belongs strictly to the configured project."""
    normalized_project = project_key.strip().upper()
    if not PROJECT_KEY_RE.fullmatch(normalized_project):
        raise ValueError(f"Invalid project key: {project_key!r}")
    normalized_key = issue_key.strip().upper()
    pattern = rf"^{re.escape(normalized_project)}-[0-9]+$"
    if not re.fullmatch(pattern, normalized_key):
        raise ValueError(
            f"Issue key {issue_key!r} is outside allowed project {normalized_project}."
        )
    return normalized_key


def validate_idempotency_key(idempotency_key: str) -> str:
    """Validate an application-level idempotency key."""
    cleaned = idempotency_key.strip()
    if not IDEMPOTENCY_KEY_RE.fullmatch(cleaned):
        raise ValueError(
            "Invalid idempotency key (allowed: 1-128 chars of A-Za-z0-9._:-)."
        )
    return cleaned


def validate_label(label: str) -> str:
    """Validate a Jira label string used in JQL filters."""
    cleaned = label.strip()
    if not LABEL_RE.fullmatch(cleaned):
        raise ValueError("Invalid label (allowed: 1-255 chars of A-Za-z0-9._:-).")
    return cleaned


def validate_jql_extra(jql_extra: str) -> str:
    """Validate extra JQL filter cannot break parentheses or escape project scope."""
    cleaned = jql_extra.strip()
    if not cleaned:
        raise ValueError("jql_extra cannot be empty whitespace.")

    depth = 0
    in_quote: str | None = None
    escaped = False
    unquoted_chars: list[str] = []

    for ch in cleaned:
        if in_quote is not None:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == in_quote:
                in_quote = None
                unquoted_chars.append(" ")
            continue
        if ch in ("'", '"'):
            in_quote = ch
            unquoted_chars.append(" ")
            continue
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth < 0:
                raise ValueError("jql_extra has unbalanced closing parenthesis.")
        unquoted_chars.append(ch)

    if in_quote is not None:
        raise ValueError("jql_extra has an unterminated quoted string.")
    if depth != 0:
        raise ValueError("jql_extra has unbalanced parentheses.")

    unquoted = "".join(unquoted_chars)
    if FORBIDDEN_JQL_RE.search(unquoted):
        raise ValueError(
            "jql_extra cannot override 'project' scope or include 'ORDER BY'."
        )
    return cleaned


def validate_https_url(url: str) -> str:
    """Validate that a PR or remote link URL uses https://."""
    cleaned = url.strip()
    parsed = urllib.parse.urlparse(cleaned)
    if parsed.scheme != "https" or not parsed.netloc:
        raise ValueError(f"URL must be a valid https:// URL: {url!r}")
    return cleaned


def adf_to_text(node: Any) -> str:
    """Recursively convert Atlassian Document Format (ADF) JSON to plain text."""
    if not isinstance(node, dict):
        return ""
    node_type = node.get("type")
    if node_type == "text":
        return str(node.get("text", ""))
    if node_type == "hardBreak":
        return "\n"
    if node_type == "mention":
        attrs = node.get("attrs") or {}
        return str(attrs.get("text", ""))
    if node_type == "inlineCard":
        attrs = node.get("attrs") or {}
        return str(attrs.get("url", ""))

    children = [adf_to_text(child) for child in node.get("content", [])]
    if node_type == "listItem":
        item_text = "".join(children).strip()
        return f"- {item_text}\n" if item_text else ""
    if node_type in ("paragraph", "heading", "codeBlock"):
        body = "".join(children).rstrip("\n")
        return f"{body}\n" if body else ""
    if node_type in ("bulletList", "orderedList", "blockquote"):
        return "".join(children)
    return "".join(children)


def text_to_adf(text: str) -> dict[str, Any]:
    """Convert plain text paragraphs into a valid ADF v1 document."""
    cleaned = (text or "").strip()
    if not cleaned:
        raise ValueError("Comment or description text cannot be empty.")
    blocks = [block.strip() for block in re.split(r"\n\s*\n", cleaned) if block.strip()]
    content = []
    for block in blocks:
        lines = block.split("\n")
        para_content: list[dict[str, Any]] = []
        for idx, line in enumerate(lines):
            if idx > 0:
                para_content.append({"type": "hardBreak"})
            para_content.append({"type": "text", "text": line[:30000]})
        content.append({"type": "paragraph", "content": para_content})
    return {"type": "doc", "version": 1, "content": content}


def extract_acceptance_criteria(description_text: str) -> dict[str, Any]:
    """Extract canonical metadata and acceptance criteria hints from issue text."""
    extracted: dict[str, Any] = {
        "external_stable_id": None,
        "canonical_task_file": None,
        "dependencies": None,
        "implement_and_verify": None,
        "pr_dod": None,
        "acceptance_criteria": [],
    }
    if not description_text:
        return extracted

    lines = [line.strip() for line in description_text.splitlines() if line.strip()]
    in_ac_section = False
    for line in lines:
        lower = line.lower()
        if lower.startswith("external stable id:"):
            extracted["external_stable_id"] = line.split(":", 1)[1].strip()
            in_ac_section = False
        elif lower.startswith("canonical task file:"):
            extracted["canonical_task_file"] = line.split(":", 1)[1].strip()
            in_ac_section = False
        elif lower.startswith("dependencies:"):
            extracted["dependencies"] = line.split(":", 1)[1].strip()
            in_ac_section = False
        elif lower.startswith("implement and verify:"):
            extracted["implement_and_verify"] = line.split(":", 1)[1].strip()
            in_ac_section = False
        elif lower.startswith("pr/dod:"):
            extracted["pr_dod"] = line.split(":", 1)[1].strip()
            in_ac_section = False
        elif "acceptance criteria" in lower:
            after = line.split(":", 1)[1].strip() if ":" in line else ""
            if after:
                extracted["acceptance_criteria"].append(after)
            in_ac_section = True
        elif in_ac_section:
            if line.startswith(("-", "*", "•")) or re.match(r"^\d+[\.)]\s+", line):
                extracted["acceptance_criteria"].append(line)
            elif ":" in line and re.match(r"^[A-Za-z][A-Za-z0-9 /_-]{1,32}:", line):
                in_ac_section = False
            else:
                extracted["acceptance_criteria"].append(line)

    return extracted


def summarize_issue_links(issuelinks: list[dict[str, Any]] | None) -> list[dict[str, Any]]:
    """Summarize Jira issue links into structured dependency records."""
    links: list[dict[str, Any]] = []
    for link in issuelinks or []:
        link_type = (link.get("type") or {}).get("name", "Unknown")
        if "outwardIssue" in link:
            direction = "outward"
            target = link.get("outwardIssue") or {}
        elif "inwardIssue" in link:
            direction = "inward"
            target = link.get("inwardIssue") or {}
        else:
            continue
        fields = target.get("fields") or {}
        links.append(
            {
                "type": link_type,
                "direction": direction,
                "key": target.get("key"),
                "summary": fields.get("summary"),
                "status": (fields.get("status") or {}).get("name"),
            }
        )
    return links


def _parse_retry_after(headers: Any) -> float | None:
    if not headers:
        return None
    raw = headers.get("Retry-After")
    if raw is None:
        return None
    try:
        delay = float(str(raw).strip())
    except ValueError:
        return None
    if delay < 0:
        return 0.0
    return min(delay, MAX_RETRY_AFTER_SECONDS)


def _extract_error_message(raw_body: str, fallback: str) -> str:
    if not raw_body:
        return fallback
    try:
        parsed = json.loads(raw_body)
        if isinstance(parsed, dict):
            parts: list[str] = []
            for msg in parsed.get("errorMessages") or []:
                if msg:
                    parts.append(str(msg))
            errors = parsed.get("errors")
            if isinstance(errors, dict):
                for field_name, msg in errors.items():
                    parts.append(f"{field_name}: {msg}")
            if parts:
                return "; ".join(parts)[:MAX_ERROR_BODY_LEN]
            if parsed.get("message"):
                return str(parsed["message"])[:MAX_ERROR_BODY_LEN]
    except json.JSONDecodeError:
        pass
    return raw_body.strip()[:MAX_ERROR_BODY_LEN] or fallback


class JiraClient:
    """Safe, project-scoped Jira Cloud REST API v3 client."""

    def __init__(
        self,
        config: JiraConfig,
        *,
        max_retries: int = 3,
        backoff_base: float = 1.0,
        timeout: float = DEFAULT_TIMEOUT_SECONDS,
        opener: Callable[..., Any] = urllib.request.urlopen,
        sleep_fn: Callable[[float], None] = time.sleep,
    ) -> None:
        self.config = config
        self.max_retries = max_retries
        self.backoff_base = backoff_base
        self.timeout = timeout
        self._opener = opener
        self._sleep = sleep_fn

    def _build_url(self, path: str, query: dict[str, Any] | None = None) -> str:
        rel_path = path if path.startswith("/") else f"/{path}"
        url = f"{self.config.base_url}{rel_path}"
        if query:
            url = f"{url}?{urllib.parse.urlencode(query, doseq=True)}"
        return url

    def _map_http_error(
        self, status: int, method: str, path: str, message: str
    ) -> JiraApiError:
        safe_msg = self.config.redact(message)
        if status == 401:
            return JiraAuthError(status, method, path, safe_msg)
        if status == 403:
            return JiraPermissionError(status, method, path, safe_msg)
        if status == 404:
            return JiraNotFoundError(status, method, path, safe_msg)
        if status == 429:
            return JiraRateLimitError(status, method, path, safe_msg)
        if 500 <= status <= 599:
            return JiraServerError(status, method, path, safe_msg)
        return JiraApiError(status, method, path, safe_msg)

    def request(
        self,
        method: str,
        path: str,
        payload: dict[str, Any] | None = None,
        query: dict[str, Any] | None = None,
        *,
        idempotent: bool | None = None,
    ) -> tuple[int, Any]:
        """Perform an HTTP request with retry safety tuned to idempotency.

        Non-idempotent requests (default for POST/PATCH) never retry on 5xx,
        timeouts, or connection errors so ambiguous failures cannot duplicate
        comments, create duplicate issues, or trigger unintended transitions.
        HTTP 429 (rejected pre-execution by the gateway) is retried honoring
        Retry-After (capped at 60s).
        """
        method_upper = method.upper()
        is_idempotent = (
            method_upper in IDEMPOTENT_HTTP_METHODS
            if idempotent is None
            else bool(idempotent)
        )
        url = self._build_url(path, query)
        body = (
            None
            if payload is None
            else json.dumps(payload, ensure_ascii=False).encode("utf-8")
        )
        headers = {
            "Authorization": self.config.authorization_header(),
            "Accept": "application/json",
        }
        if body is not None:
            headers["Content-Type"] = "application/json"

        last_error: JiraApiError | None = None
        for attempt in range(self.max_retries + 1):
            req = urllib.request.Request(
                url, data=body, headers=headers, method=method_upper
            )
            try:
                with self._opener(req, timeout=self.timeout) as resp:
                    status = int(getattr(resp, "status", resp.getcode()))
                    raw = resp.read()
                    if status == 204 or not raw:
                        return status, {}
                    text = raw.decode("utf-8")
                    return status, json.loads(text) if text.strip() else {}
            except urllib.error.HTTPError as exc:
                status = int(exc.code)
                try:
                    raw_err = exc.read().decode("utf-8", errors="replace")
                except Exception:
                    raw_err = ""
                err_msg = _extract_error_message(raw_err, str(exc.reason or "HTTP error"))
                mapped = self._map_http_error(status, method_upper, path, err_msg)
                should_retry = (
                    status == 429
                    or (is_idempotent and status in RETRYABLE_HTTP_CODES)
                )
                if should_retry and attempt < self.max_retries:
                    retry_after = _parse_retry_after(getattr(exc, "headers", None))
                    delay = (
                        retry_after
                        if status == 429 and retry_after is not None
                        else self.backoff_base * (2**attempt)
                    )
                    self._sleep(delay)
                    last_error = mapped
                    continue
                raise mapped from None
            except (urllib.error.URLError, TimeoutError, OSError) as exc:
                reason = getattr(exc, "reason", exc)
                safe_msg = self.config.redact(str(reason))[:MAX_ERROR_BODY_LEN]
                mapped = JiraNetworkError(None, method_upper, path, safe_msg)
                if is_idempotent and attempt < self.max_retries:
                    self._sleep(self.backoff_base * (2**attempt))
                    last_error = mapped
                    continue
                raise mapped from None

        if last_error is not None:
            raise last_error
        raise JiraNetworkError(None, method_upper, path, "Request retries exhausted")

    def verify(self) -> dict[str, Any]:
        """Run read-only connectivity, project, permission, and JQL checks."""
        myself_status, myself_data = self.request("GET", "/rest/api/3/myself")
        account = {
            k: myself_data.get(k)
            for k in ("accountId", "displayName", "active", "accountType", "timeZone")
            if isinstance(myself_data, dict) and k in myself_data
        }

        proj_path = f"/rest/api/3/project/{urllib.parse.quote(self.config.project_key, safe='')}"
        proj_status, proj_data = self.request("GET", proj_path)
        project = {
            k: proj_data.get(k)
            for k in ("id", "key", "name", "projectTypeKey", "simplified")
            if isinstance(proj_data, dict) and k in proj_data
        }

        perm_status, perm_data = self.request(
            "GET",
            "/rest/api/3/mypermissions",
            query={
                "projectKey": self.config.project_key,
                "permissions": ",".join(DEFAULT_PERMISSIONS),
            },
        )
        permissions: dict[str, bool] = {}
        if isinstance(perm_data, dict):
            raw_perms = perm_data.get("permissions") or {}
            for perm_name in DEFAULT_PERMISSIONS:
                entry = raw_perms.get(perm_name) or {}
                permissions[perm_name] = bool(entry.get("havePermission"))

        jql = f"project = {self.config.project_key} AND resolution IS EMPTY ORDER BY priority DESC, key ASC"
        search_status, search_data = self.request(
            "POST",
            "/rest/api/3/search/jql",
            payload={"jql": jql, "maxResults": 1, "fields": ["summary", "status", "priority"]},
            idempotent=True,
        )
        issues = search_data.get("issues", []) if isinstance(search_data, dict) else []
        sample_issue_key = issues[0].get("key") if issues else None

        return {
            "base_url": self.config.base_url,
            "site_url": self.config.site_url,
            "cloud_id": self.config.cloud_id,
            "project_key": self.config.project_key,
            "auth_source": self.config.auth_source,
            "checks": {
                "myself": {"http_status": myself_status, "account": account},
                "project": {"http_status": proj_status, "project": project},
                "permissions": {"http_status": perm_status, "permissions": permissions},
                "search_jql": {
                    "http_status": search_status,
                    "sample_issue_key": sample_issue_key,
                    "is_last": bool(search_data.get("isLast", True))
                    if isinstance(search_data, dict)
                    else True,
                },
            },
        }

    def list_unresolved(
        self,
        *,
        status: str | None = None,
        priority: str | None = None,
        jql_extra: str | None = None,
        max_pages: int | None = None,
        limit: int | None = None,
        page_size: int = 100,
        fields: tuple[str, ...] = DEFAULT_LIST_FIELDS,
    ) -> dict[str, Any]:
        """Fetch unresolved issues strictly within the configured project with pagination."""
        if max_pages is not None and max_pages < 1:
            raise ValueError("max_pages must be >= 1.")
        if limit is not None and limit < 1:
            raise ValueError("limit must be >= 1.")
        if not (1 <= page_size <= 100):
            raise ValueError("page_size must be between 1 and 100.")

        clauses = [f"project = {self.config.project_key}", "resolution IS EMPTY"]
        if status:
            escaped = status.replace('"', '\\"')
            clauses.append(f'status = "{escaped}"')
        if priority:
            escaped = priority.replace('"', '\\"')
            clauses.append(f'priority = "{escaped}"')
        if jql_extra is not None:
            safe_extra = validate_jql_extra(jql_extra)
            clauses.append(f"({safe_extra})")
        jql = " AND ".join(clauses) + " ORDER BY priority DESC, key ASC"

        all_issues: list[dict[str, Any]] = []
        pages: list[dict[str, Any]] = []
        seen_tokens: set[str] = set()
        next_token: str | None = None
        is_last = True

        while True:
            if max_pages is not None and len(pages) >= max_pages:
                break
            req_size = page_size
            if limit is not None:
                remaining = limit - len(all_issues)
                if remaining <= 0:
                    break
                req_size = min(req_size, remaining)

            payload: dict[str, Any] = {
                "jql": jql,
                "maxResults": req_size,
                "fields": list(fields),
            }
            if next_token:
                payload["nextPageToken"] = next_token

            http_status, data = self.request(
                "POST", "/rest/api/3/search/jql", payload=payload, idempotent=True
            )
            batch = data.get("issues", []) if isinstance(data, dict) else []
            for item in batch:
                item_key = item.get("key")
                if item_key is not None:
                    validate_issue_key(str(item_key), self.config.project_key)

            returned_token = data.get("nextPageToken") if isinstance(data, dict) else None
            is_last = (
                bool(data.get("isLast", not bool(returned_token)))
                if isinstance(data, dict)
                else True
            )
            pages.append(
                {
                    "page": len(pages) + 1,
                    "http_status": http_status,
                    "count": len(batch),
                    "is_last": is_last,
                }
            )
            all_issues.extend(batch)
            if limit is not None and len(all_issues) >= limit:
                all_issues = all_issues[:limit]
                break
            if is_last or not returned_token:
                break
            token_str = str(returned_token)
            if token_str in seen_tokens:
                raise JiraApiError(
                    http_status,
                    "POST",
                    "/rest/api/3/search/jql",
                    "Pagination loop detected: repeated nextPageToken.",
                )
            seen_tokens.add(token_str)
            next_token = token_str

        status_counts = Counter(
            ((item.get("fields") or {}).get("status") or {}).get("name", "Unknown")
            for item in all_issues
        )
        priority_counts = Counter(
            ((item.get("fields") or {}).get("priority") or {}).get("name", "None")
            for item in all_issues
        )
        type_counts = Counter(
            ((item.get("fields") or {}).get("issuetype") or {}).get("name", "Unknown")
            for item in all_issues
        )
        with_links = sum(
            1 for item in all_issues if (item.get("fields") or {}).get("issuelinks")
        )

        return {
            "project_key": self.config.project_key,
            "jql": jql,
            "total_returned": len(all_issues),
            "is_last": is_last,
            "pages": pages,
            "counts": {
                "status": dict(status_counts),
                "priority": dict(priority_counts),
                "issuetype": dict(type_counts),
                "with_issue_links": with_links,
            },
            "issues": all_issues,
        }

    def get_transitions(self, issue_key: str) -> tuple[int, list[dict[str, Any]]]:
        """Fetch available workflow transitions for an issue in the configured project."""
        key = validate_issue_key(issue_key, self.config.project_key)
        status, data = self.request("GET", f"/rest/api/3/issue/{key}/transitions")
        transitions = data.get("transitions", []) if isinstance(data, dict) else []
        simplified = [
            {
                "id": str(t.get("id", "")),
                "name": t.get("name", ""),
                "to": (t.get("to") or {}).get("name", ""),
            }
            for t in transitions
        ]
        return status, simplified

    def get_issue_status(self, issue_key: str) -> tuple[int, str]:
        """Fetch the current workflow status name for an issue in the configured project."""
        key = validate_issue_key(issue_key, self.config.project_key)
        http_status, data = self.request(
            "GET", f"/rest/api/3/issue/{key}", query={"fields": "status"}
        )
        fields = data.get("fields") if isinstance(data, dict) else {}
        status_name = ((fields or {}).get("status") or {}).get("name", "")
        return http_status, str(status_name)

    def _find_comment_by_marker(
        self, issue_key: str, marker: str
    ) -> tuple[int, str | None]:
        """Paginate existing issue comments looking for an exact idempotency marker."""
        start_at = 0
        max_results = 100
        last_status = 200
        while True:
            last_status, data = self.request(
                "GET",
                f"/rest/api/3/issue/{issue_key}/comment",
                query={"startAt": start_at, "maxResults": max_results},
            )
            comments = data.get("comments", []) if isinstance(data, dict) else []
            for comment_obj in comments:
                body_text = adf_to_text(comment_obj.get("body"))
                if marker in body_text:
                    return last_status, str(comment_obj.get("id", ""))
            total = int(data.get("total", len(comments))) if isinstance(data, dict) else 0
            start_at += len(comments)
            if not comments or start_at >= total:
                break
        return last_status, None

    def get_issue_details(self, issue_key: str) -> dict[str, Any]:
        """Fetch full details, transitions, dependencies, and remote links for an issue."""
        key = validate_issue_key(issue_key, self.config.project_key)
        issue_status, issue_data = self.request("GET", f"/rest/api/3/issue/{key}")
        trans_status, transitions = self.get_transitions(key)
        rl_status, rl_data = self.request("GET", f"/rest/api/3/issue/{key}/remotelink")

        fields = issue_data.get("fields") or {}
        desc_text = adf_to_text(fields.get("description")).strip()
        ac_info = extract_acceptance_criteria(desc_text)
        links = summarize_issue_links(fields.get("issuelinks"))
        parent = fields.get("parent") or {}

        remote_links = []
        if isinstance(rl_data, list):
            for rl in rl_data:
                obj = rl.get("object") or {}
                remote_links.append(
                    {
                        "id": rl.get("id"),
                        "globalId": rl.get("globalId"),
                        "title": obj.get("title"),
                        "url": obj.get("url"),
                        "summary": obj.get("summary"),
                    }
                )

        return {
            "key": issue_data.get("key", key),
            "http_statuses": {
                "issue": issue_status,
                "transitions": trans_status,
                "remotelink": rl_status,
            },
            "summary": fields.get("summary"),
            "status": (fields.get("status") or {}).get("name"),
            "priority": (fields.get("priority") or {}).get("name"),
            "issuetype": (fields.get("issuetype") or {}).get("name"),
            "labels": fields.get("labels") or [],
            "parent": {
                "key": parent.get("key"),
                "summary": (parent.get("fields") or {}).get("summary"),
            }
            if parent.get("key")
            else None,
            "description_text": desc_text,
            "extracted": ac_info,
            "dependencies": links,
            "transitions": transitions,
            "remote_links": remote_links,
        }

    def transition_issue(
        self,
        issue_key: str,
        *,
        to_name: str | None = None,
        transition_id: str | None = None,
        expected_current_status: str | None = None,
        comment: str | None = None,
        idempotency_key: str | None = None,
        dry_run: bool = False,
    ) -> dict[str, Any]:
        """Transition an issue with current-status precondition and idempotency skip."""
        key = validate_issue_key(issue_key, self.config.project_key)
        if bool(to_name) == bool(transition_id):
            raise ValueError("Provide exactly one of --to or --transition-id.")

        status_http, current_status = self.get_issue_status(key)
        if (
            expected_current_status is not None
            and current_status.strip().lower() != expected_current_status.strip().lower()
        ):
            raise ValueError(
                f"Status precondition failed for {key}: expected "
                f"{expected_current_status!r}, current status is {current_status!r}."
            )

        trans_status, transitions = self.get_transitions(key)
        selected: dict[str, Any] | None = None
        if transition_id:
            for item in transitions:
                if item["id"] == str(transition_id).strip():
                    selected = item
                    break
        elif to_name:
            target = to_name.strip().lower()
            for item in transitions:
                if (
                    item["name"].strip().lower() == target
                    or item["to"].strip().lower() == target
                ):
                    selected = item
                    break
        if selected is None:
            available = ", ".join(
                f"{t['id']}:{t['name']}->{t['to']}" for t in transitions
            )
            raise ValueError(
                f"Transition not available for {key}. Available transitions: {available or 'none'}"
            )

        already_in_target = (
            bool(current_status)
            and current_status.strip().lower() == selected["to"].strip().lower()
        )
        payload: dict[str, Any] = {"transition": {"id": selected["id"]}}
        result: dict[str, Any] = {
            "dry_run": dry_run,
            "issue_key": key,
            "current_status": current_status,
            "status_http_status": status_http,
            "transitions_http_status": trans_status,
            "selected_transition": selected,
            "endpoint": f"/rest/api/3/issue/{key}/transitions",
            "payload": payload,
        }

        if already_in_target:
            result["skipped"] = True
            result["reason"] = "already_in_target_status"
            result["http_status"] = status_http
        elif not dry_run:
            post_status, post_data = self.request(
                "POST",
                f"/rest/api/3/issue/{key}/transitions",
                payload=payload,
                idempotent=False,
            )
            result["http_status"] = post_status
            result["response"] = post_data

        if comment:
            comment_result = self.add_comment(
                key,
                comment,
                idempotency_key=idempotency_key,
                dry_run=dry_run,
            )
            result["comment_result"] = comment_result
            if "http_status" in comment_result:
                result["comment_http_status"] = comment_result["http_status"]
            if "response" in comment_result:
                result["comment_response"] = comment_result["response"]
            result["comment_endpoint"] = comment_result["endpoint"]
            result["comment_payload"] = comment_result["payload"]

        return result

    def add_comment(
        self,
        issue_key: str,
        body_text: str,
        *,
        idempotency_key: str | None = None,
        dry_run: bool = False,
    ) -> dict[str, Any]:
        """Add an ADF comment safely (non-retryable POST + optional marker dedup)."""
        key = validate_issue_key(issue_key, self.config.project_key)
        text = (body_text or "").strip()
        if not text:
            raise ValueError("Comment or description text cannot be empty.")

        endpoint = f"/rest/api/3/issue/{key}/comment"
        normalized_idem_key: str | None = None
        existing_comment_id: str | None = None
        comments_http_status: int | None = None

        if idempotency_key is not None:
            normalized_idem_key = validate_idempotency_key(idempotency_key)
            marker = f"[idempotency:{normalized_idem_key}]"
            if marker not in text:
                text = f"{text}\n\n{marker}"
            comments_http_status, existing_comment_id = self._find_comment_by_marker(
                key, marker
            )

        payload = {"body": text_to_adf(text)}
        result: dict[str, Any] = {
            "dry_run": dry_run,
            "issue_key": key,
            "endpoint": endpoint,
            "payload": payload,
        }
        if normalized_idem_key is not None:
            result["idempotency_key"] = normalized_idem_key
        if existing_comment_id is not None:
            result["skipped"] = True
            result["reason"] = "idempotency_key_exists"
            result["existing_comment_id"] = existing_comment_id
            result["http_status"] = comments_http_status
            return result
        if dry_run:
            return result

        http_status, data = self.request(
            "POST", endpoint, payload=payload, idempotent=False
        )
        result["http_status"] = http_status
        result["response"] = _strip_email_addresses(data)
        return result

    def link_pr(
        self,
        issue_key: str,
        pr_url: str,
        *,
        title: str | None = None,
        summary: str | None = None,
        dry_run: bool = False,
    ) -> dict[str, Any]:
        """Create or update an idempotent GitHub PR remote link on an issue."""
        key = validate_issue_key(issue_key, self.config.project_key)
        url = validate_https_url(pr_url)
        link_title = title.strip() if title else f"GitHub PR: {url.rsplit('/', 1)[-1]}"
        obj: dict[str, Any] = {"url": url, "title": link_title}
        if summary:
            obj["summary"] = summary.strip()
        payload: dict[str, Any] = {
            "globalId": f"github-pr:{url}",
            "application": {"type": "com.github", "name": "GitHub"},
            "object": obj,
        }
        endpoint = f"/rest/api/3/issue/{key}/remotelink"
        result: dict[str, Any] = {
            "dry_run": dry_run,
            "issue_key": key,
            "endpoint": endpoint,
            "payload": payload,
        }
        if dry_run:
            return result
        # Deterministic globalId makes Jira Cloud remotelink POST an idempotent upsert.
        http_status, data = self.request(
            "POST", endpoint, payload=payload, idempotent=True
        )
        result["http_status"] = http_status
        result["response"] = data
        return result

    def ensure_test_issue(
        self,
        summary: str,
        *,
        label: str = DEFAULT_TEST_ISSUE_LABEL,
        description: str = DEFAULT_TEST_ISSUE_DESC,
        dry_run: bool = False,
    ) -> dict[str, Any]:
        """Reuse or create a single dedicated integration test Task in the project."""
        clean_summary = summary.strip()
        if not clean_summary:
            raise ValueError("summary cannot be empty.")
        clean_label = validate_label(label)

        # Intentionally omits `resolution IS EMPTY` so resolved test issues are reused.
        jql = f'project = {self.config.project_key} AND labels = "{clean_label}" ORDER BY key ASC'
        search_status, search_data = self.request(
            "POST",
            "/rest/api/3/search/jql",
            payload={
                "jql": jql,
                "maxResults": 5,
                "fields": ["summary", "status", "issuetype", "labels"],
            },
            idempotent=True,
        )
        matches = search_data.get("issues", []) if isinstance(search_data, dict) else []
        if matches:
            existing = matches[0]
            existing_key = validate_issue_key(
                str(existing.get("key", "")), self.config.project_key
            )
            fields = existing.get("fields") or {}
            return {
                "created": False,
                "reused": True,
                "dry_run": dry_run,
                "issue_key": existing_key,
                "status": (fields.get("status") or {}).get("name"),
                "summary": fields.get("summary"),
                "label": clean_label,
                "http_status": search_status,
            }

        payload: dict[str, Any] = {
            "fields": {
                "project": {"key": self.config.project_key},
                "issuetype": {"name": "Task"},
                "summary": clean_summary[:255],
                "description": text_to_adf(description),
                "labels": [clean_label],
            }
        }
        if dry_run:
            return {
                "created": False,
                "reused": False,
                "dry_run": True,
                "label": clean_label,
                "search_http_status": search_status,
                "endpoint": "/rest/api/3/issue",
                "payload": payload,
            }

        create_status, create_data = self.request(
            "POST", "/rest/api/3/issue", payload=payload, idempotent=False
        )
        new_key = validate_issue_key(
            str((create_data or {}).get("key", "")), self.config.project_key
        )
        return {
            "created": True,
            "reused": False,
            "dry_run": False,
            "issue_key": new_key,
            "label": clean_label,
            "http_status": create_status,
            "response": create_data,
        }


def _strip_email_addresses(obj: Any) -> Any:
    """Recursively remove emailAddress fields from Jira JSON responses."""
    if isinstance(obj, dict):
        return {
            k: _strip_email_addresses(v)
            for k, v in obj.items()
            if k != "emailAddress"
        }
    if isinstance(obj, list):
        return [_strip_email_addresses(item) for item in obj]
    return obj


def _print_json(data: Any) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2))


def _format_verify(report: dict[str, Any]) -> None:
    checks = report["checks"]
    myself = checks["myself"]
    proj = checks["project"]
    perms = checks["permissions"]
    search = checks["search_jql"]
    print(f"Jira Base URL: {report['base_url']}")
    print(f"Project Key: {report['project_key']} | Auth Source: {report['auth_source']}")
    print(f"GET /rest/api/3/myself: HTTP {myself['http_status']} ({myself['account'].get('displayName', 'unknown')}, active={myself['account'].get('active')})")
    print(f"GET /rest/api/3/project/{report['project_key']}: HTTP {proj['http_status']} (id={proj['project'].get('id')}, name={proj['project'].get('name')})")
    print(f"GET /rest/api/3/mypermissions: HTTP {perms['http_status']}")
    for name, allowed in perms["permissions"].items():
        print(f"  - {name}: {allowed}")
    print(f"POST /rest/api/3/search/jql: HTTP {search['http_status']} (sample={search['sample_issue_key']})")


def _format_list(report: dict[str, Any]) -> None:
    print(f"Project: {report['project_key']} | Returned: {report['total_returned']} | Pages: {len(report['pages'])} | isLast: {report['is_last']}")
    print(f"Statuses: {report['counts']['status']}")
    print(f"Priorities: {report['counts']['priority']}")
    print(f"Types: {report['counts']['issuetype']}")
    print(f"With issue links: {report['counts']['with_issue_links']}")
    print("-" * 96)
    for item in report["issues"]:
        fields = item.get("fields") or {}
        st = (fields.get("status") or {}).get("name", "-")
        pr = (fields.get("priority") or {}).get("name", "-")
        it = (fields.get("issuetype") or {}).get("name", "-")
        summary = fields.get("summary", "")
        print(f"{item.get('key', '?'):10s} | {st:12s} | {pr:8s} | {it:7s} | {summary}")


def _format_issue(report: dict[str, Any]) -> None:
    print(f"Issue: {report['key']} (HTTP issue={report['http_statuses']['issue']}, transitions={report['http_statuses']['transitions']}, remotelink={report['http_statuses']['remotelink']})")
    print(f"Summary: {report['summary']}")
    print(f"Type: {report['issuetype']} | Status: {report['status']} | Priority: {report['priority']}")
    if report["labels"]:
        print(f"Labels: {', '.join(report['labels'])}")
    if report["parent"]:
        print(f"Parent: {report['parent']['key']} ({report['parent']['summary']})")
    extracted = report["extracted"]
    if extracted.get("external_stable_id"):
        print(f"External Stable ID: {extracted['external_stable_id']}")
    if extracted.get("canonical_task_file"):
        print(f"Canonical Task File: {extracted['canonical_task_file']}")
    if extracted.get("dependencies"):
        print(f"Declared Dependencies: {extracted['dependencies']}")
    if extracted.get("implement_and_verify"):
        print(f"Implement and Verify: {extracted['implement_and_verify']}")
    if extracted.get("pr_dod"):
        print(f"PR/DoD: {extracted['pr_dod']}")
    if extracted.get("acceptance_criteria"):
        print("Acceptance Criteria:")
        for line in extracted["acceptance_criteria"]:
            print(f"  {line}")
    print(f"Issue Links ({len(report['dependencies'])}):")
    for link in report["dependencies"]:
        print(f"  - [{link['direction']}] {link['type']}: {link['key']} ({link['status']}) {link['summary']}")
    print(f"Available Transitions ({len(report['transitions'])}):")
    for tr in report["transitions"]:
        print(f"  - id={tr['id']}: {tr['name']} -> {tr['to']}")
    print(f"Remote Links ({len(report['remote_links'])}):")
    for rl in report["remote_links"]:
        print(f"  - {rl['title']}: {rl['url']}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Reusable Jira Cloud REST API v3 client (project-scoped, no secrets logged)."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_verify = sub.add_parser("verify", help="Verify auth, project access, permissions, and JQL search.")
    p_verify.add_argument("--json", action="store_true", help="Output JSON.")

    p_list = sub.add_parser("list", help="List unresolved issues via paginated POST /rest/api/3/search/jql.")
    p_list.add_argument("--status", help="Filter by exact status name.")
    p_list.add_argument("--priority", help="Filter by exact priority name.")
    p_list.add_argument("--jql-extra", help="Additional JQL clause combined with AND (cannot override project).")
    p_list.add_argument("--max-pages", type=int, help="Maximum number of pages to fetch.")
    p_list.add_argument("--limit", type=int, help="Maximum number of issues to return.")
    p_list.add_argument("--json", action="store_true", help="Output JSON.")

    p_issue = sub.add_parser("issue", help="Fetch details, acceptance criteria, links, and transitions for an issue.")
    p_issue.add_argument("issue_key", help="Issue key in the configured project (e.g. USYD-71).")
    p_issue.add_argument("--json", action="store_true", help="Output JSON.")

    p_trans_list = sub.add_parser("transitions", help="List available transitions for an issue.")
    p_trans_list.add_argument("issue_key", help="Issue key in the configured project.")
    p_trans_list.add_argument("--json", action="store_true", help="Output JSON.")

    p_trans = sub.add_parser("transition", help="Transition an issue status (supports --dry-run and precondition).")
    p_trans.add_argument("issue_key", help="Issue key in the configured project.")
    target_group = p_trans.add_mutually_exclusive_group(required=True)
    target_group.add_argument("--to", dest="to_name", help="Target transition name or status name.")
    target_group.add_argument("--transition-id", help="Exact Jira transition ID.")
    p_trans.add_argument("--expected-status", dest="expected_current_status", help="Abort if current status differs.")
    p_trans.add_argument("--comment", help="Optional plain-text comment posted after transition.")
    p_trans.add_argument("--idempotency-key", help="Optional idempotency key for the attached comment.")
    p_trans.add_argument("--dry-run", action="store_true", help="Print planned payload without modifying Jira.")

    p_comment = sub.add_parser("comment", help="Add an ADF comment to an issue (supports --dry-run and dedup).")
    p_comment.add_argument("issue_key", help="Issue key in the configured project.")
    body_group = p_comment.add_mutually_exclusive_group(required=True)
    body_group.add_argument("--body", help="Comment text.")
    body_group.add_argument("--body-file", type=Path, help="Read comment text from UTF-8 file.")
    p_comment.add_argument("--idempotency-key", help="Prevent duplicate comment creation on retry/re-run.")
    p_comment.add_argument("--dry-run", action="store_true", help="Print planned payload without modifying Jira.")

    p_link = sub.add_parser("link-pr", help="Link a GitHub pull request URL to an issue (supports --dry-run).")
    p_link.add_argument("issue_key", help="Issue key in the configured project.")
    p_link.add_argument("--url", required=True, help="HTTPS pull request URL.")
    p_link.add_argument("--title", help="Link title.")
    p_link.add_argument("--summary", help="Optional short summary.")
    p_link.add_argument("--dry-run", action="store_true", help="Print planned payload without modifying Jira.")

    p_test = sub.add_parser("ensure-test-issue", help="Reuse or create one dedicated integration test Task.")
    p_test.add_argument("--summary", required=True, help="Summary for the test Task if created.")
    p_test.add_argument("--label", default=DEFAULT_TEST_ISSUE_LABEL, help="Unique label used to locate/reuse the test Task.")
    p_test.add_argument("--description", default=DEFAULT_TEST_ISSUE_DESC, help="Description if created.")
    p_test.add_argument("--dry-run", action="store_true", help="Print planned payload without creating an issue.")

    return parser


def main(argv: list[str] | None = None, client: JiraClient | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        active_client = client if client is not None else JiraClient(JiraConfig.from_env())
        if args.command == "verify":
            report = active_client.verify()
            if args.json:
                _print_json(report)
            else:
                _format_verify(report)
            return 0

        if args.command == "list":
            report = active_client.list_unresolved(
                status=args.status,
                priority=args.priority,
                jql_extra=args.jql_extra,
                max_pages=args.max_pages,
                limit=args.limit,
            )
            if args.json:
                _print_json(report)
            else:
                _format_list(report)
            return 0

        if args.command == "issue":
            report = active_client.get_issue_details(args.issue_key)
            if args.json:
                _print_json(report)
            else:
                _format_issue(report)
            return 0

        if args.command == "transitions":
            http_status, transitions = active_client.get_transitions(args.issue_key)
            if args.json:
                _print_json(
                    {
                        "issue_key": validate_issue_key(
                            args.issue_key, active_client.config.project_key
                        ),
                        "http_status": http_status,
                        "transitions": transitions,
                    }
                )
            else:
                print(
                    f"Transitions for {args.issue_key.upper()} (HTTP {http_status}):"
                )
                for tr in transitions:
                    print(f"  - id={tr['id']}: {tr['name']} -> {tr['to']}")
            return 0

        if args.command == "transition":
            result = active_client.transition_issue(
                args.issue_key,
                to_name=args.to_name,
                transition_id=args.transition_id,
                expected_current_status=args.expected_current_status,
                comment=args.comment,
                idempotency_key=args.idempotency_key,
                dry_run=args.dry_run,
            )
            _print_json(result)
            return 0

        if args.command == "comment":
            text = (
                args.body_file.read_text(encoding="utf-8")
                if args.body_file is not None
                else args.body
            )
            result = active_client.add_comment(
                args.issue_key,
                text,
                idempotency_key=args.idempotency_key,
                dry_run=args.dry_run,
            )
            _print_json(result)
            return 0

        if args.command == "link-pr":
            result = active_client.link_pr(
                args.issue_key,
                args.url,
                title=args.title,
                summary=args.summary,
                dry_run=args.dry_run,
            )
            _print_json(result)
            return 0

        if args.command == "ensure-test-issue":
            result = active_client.ensure_test_issue(
                args.summary,
                label=args.label,
                description=args.description,
                dry_run=args.dry_run,
            )
            _print_json(result)
            return 0

        raise ValueError(f"Unsupported command: {args.command}")
    except JiraApiError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return exc.exit_code
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
