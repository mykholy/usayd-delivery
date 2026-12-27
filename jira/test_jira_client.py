import io
import json
import unittest
from unittest.mock import patch
import urllib.error

import jira_client


class FakeResponse:
    def __init__(self, status: int, body: object = None, raw: bytes | None = None):
        self.status = status
        if raw is not None:
            self._raw = raw
        elif body is None:
            self._raw = b""
        else:
            self._raw = json.dumps(body).encode("utf-8")

    def read(self) -> bytes:
        return self._raw

    def getcode(self) -> int:
        return self.status

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False


def make_http_error(code: int, body: object, headers: dict[str, str] | None = None):
    raw = (
        body.encode("utf-8")
        if isinstance(body, str)
        else json.dumps(body).encode("utf-8")
    )
    return urllib.error.HTTPError(
        url="https://api.atlassian.com/ex/jira/test/rest/api/3/test",
        code=code,
        msg=f"HTTP {code}",
        hdrs=headers or {},
        fp=io.BytesIO(raw),
    )


def make_config(secret: str = "super-secret-token-value") -> jira_client.JiraConfig:
    return jira_client.JiraConfig(
        base_url="https://api.atlassian.com/ex/jira/test-cloud-id",
        project_key="USYD",
        username="bot@example.com",
        secret=secret,
        site_url="https://example.atlassian.net",
        cloud_id="test-cloud-id",
    )


class ConfigAndScopeTests(unittest.TestCase):
    def test_from_env_prefers_proxy_network_secret(self):
        env = {
            "JIRA_BASE_URL": "https://api.atlassian.com/ex/jira/cloud-1/",
            "JIRA_SITE_URL": "https://site.atlassian.net/",
            "JIRA_CLOUD_ID": "cloud-1",
            "JIRA_PROJECT_KEY": "usyd",
            "USAYD_JIRA_AUTH_VAR_USERNAME": "proxy-user@example.com",
            "USAYD_JIRA_AUTH_VAR": "proxy-secret",
            "JIRA_EMAIL": "legacy@example.com",
            "JIRA_API_TOKEN": "legacy-secret",
        }
        cfg = jira_client.JiraConfig.from_env(env)
        self.assertEqual(cfg.base_url, "https://api.atlassian.com/ex/jira/cloud-1")
        self.assertEqual(cfg.site_url, "https://site.atlassian.net")
        self.assertEqual(cfg.project_key, "USYD")
        self.assertEqual(cfg.username, "proxy-user@example.com")
        self.assertEqual(cfg.secret, "proxy-secret")

    def test_from_env_falls_back_to_email_token_and_cloud_id(self):
        env = {
            "JIRA_CLOUD_ID": "cloud-2",
            "JIRA_PROJECT_KEY": "USYD",
            "JIRA_EMAIL": "user@example.com",
            "JIRA_API_TOKEN": "tok-123",
        }
        cfg = jira_client.JiraConfig.from_env(env)
        self.assertEqual(cfg.base_url, "https://api.atlassian.com/ex/jira/cloud-2")
        self.assertEqual(cfg.username, "user@example.com")
        self.assertEqual(cfg.secret, "tok-123")

    def test_from_env_missing_fields_raise(self):
        with self.assertRaisesRegex(ValueError, "base URL"):
            jira_client.JiraConfig.from_env({"JIRA_PROJECT_KEY": "USYD"})
        with self.assertRaisesRegex(ValueError, "JIRA_PROJECT_KEY"):
            jira_client.JiraConfig.from_env(
                {"JIRA_BASE_URL": "https://api.atlassian.com/ex/jira/x"}
            )
        with self.assertRaisesRegex(ValueError, "credentials"):
            jira_client.JiraConfig.from_env(
                {
                    "JIRA_BASE_URL": "https://api.atlassian.com/ex/jira/x",
                    "JIRA_PROJECT_KEY": "USYD",
                }
            )
        with self.assertRaisesRegex(ValueError, "https://"):
            jira_client.JiraConfig.from_env(
                {
                    "JIRA_BASE_URL": "http://insecure.example.com",
                    "JIRA_PROJECT_KEY": "USYD",
                    "JIRA_EMAIL": "a@b.com",
                    "JIRA_API_TOKEN": "t",
                }
            )

    def test_validate_issue_key_scope_guardrail(self):
        self.assertEqual(jira_client.validate_issue_key("usyd-71", "USYD"), "USYD-71")
        for bad in ("OTHER-1", "USYD", "USYD-abc", "USYD-12-3", ""):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                jira_client.validate_issue_key(bad, "USYD")


class ErrorHandlingAndRetryTests(unittest.TestCase):
    def test_non_retryable_401_403_404_and_secret_redaction(self):
        secret = "s3cr3t-do-not-leak"
        cases = (
            (401, jira_client.JiraAuthError),
            (403, jira_client.JiraPermissionError),
            (404, jira_client.JiraNotFoundError),
        )
        for code, exc_cls in cases:
            calls = []

            def opener(req, timeout=30):
                calls.append(req)
                raise make_http_error(
                    code, {"errorMessages": [f"denied with {secret} and bot@example.com"]}
                )

            sleeps = []
            client = jira_client.JiraClient(
                make_config(secret), opener=opener, sleep_fn=sleeps.append
            )
            with self.subTest(code=code), self.assertRaises(exc_cls) as ctx:
                client.request("GET", "/rest/api/3/myself")
            self.assertEqual(len(calls), 1)
            self.assertEqual(sleeps, [])
            self.assertEqual(ctx.exception.status_code, code)
            self.assertNotIn(secret, str(ctx.exception))
            self.assertNotIn("bot@example.com", str(ctx.exception))
            self.assertIn("[REDACTED]", str(ctx.exception))

    def test_429_respects_retry_after_and_succeeds(self):
        attempts = []
        sleeps = []

        def opener(req, timeout=30):
            attempts.append(1)
            if len(attempts) == 1:
                raise make_http_error(429, {"message": "Rate limited"}, {"Retry-After": "3"})
            return FakeResponse(200, {"ok": True})

        client = jira_client.JiraClient(
            make_config(), max_retries=2, opener=opener, sleep_fn=sleeps.append
        )
        status, data = client.request("GET", "/rest/api/3/myself")
        self.assertEqual(status, 200)
        self.assertEqual(data, {"ok": True})
        self.assertEqual(len(attempts), 2)
        self.assertEqual(sleeps, [3.0])

    def test_429_exhausted_raises_rate_limit_error(self):
        sleeps = []

        def opener(req, timeout=30):
            raise make_http_error(429, {"message": "Too many"}, {"Retry-After": "999"})

        client = jira_client.JiraClient(
            make_config(), max_retries=2, opener=opener, sleep_fn=sleeps.append
        )
        with self.assertRaises(jira_client.JiraRateLimitError):
            client.request("GET", "/rest/api/3/myself")
        self.assertEqual(sleeps, [60.0, 60.0])

    def test_502_503_retry_then_succeed_and_exhaust(self):
        attempts = []
        sleeps = []

        def opener_recover(req, timeout=30):
            attempts.append(1)
            if len(attempts) == 1:
                raise make_http_error(502, "Bad Gateway")
            if len(attempts) == 2:
                raise make_http_error(503, "Service Unavailable")
            return FakeResponse(204)

        client = jira_client.JiraClient(
            make_config(), max_retries=3, backoff_base=0.5, opener=opener_recover, sleep_fn=sleeps.append
        )
        status, data = client.request("POST", "/rest/api/3/issue/USYD-71/transitions", {"transition": {"id": "31"}})
        self.assertEqual(status, 204)
        self.assertEqual(data, {})
        self.assertEqual(sleeps, [0.5, 1.0])

        def opener_fail(req, timeout=30):
            raise make_http_error(503, "Down")

        failing = jira_client.JiraClient(
            make_config(), max_retries=1, backoff_base=0.5, opener=opener_fail, sleep_fn=[].append
        )
        with self.assertRaises(jira_client.JiraServerError):
            failing.request("GET", "/rest/api/3/myself")

    def test_url_error_retries_and_raises_network_error(self):
        sleeps = []

        def opener(req, timeout=30):
            raise urllib.error.URLError("connection reset")

        client = jira_client.JiraClient(
            make_config(), max_retries=2, backoff_base=0.25, opener=opener, sleep_fn=sleeps.append
        )
        with self.assertRaises(jira_client.JiraNetworkError):
            client.request("GET", "/rest/api/3/myself")
        self.assertEqual(sleeps, [0.25, 0.5])


class PaginationAndAdfTests(unittest.TestCase):
    def test_list_unresolved_paginates_with_next_page_token(self):
        seen_payloads = []

        def opener(req, timeout=30):
            payload = json.loads(req.data.decode("utf-8"))
            seen_payloads.append(payload)
            if "nextPageToken" not in payload:
                return FakeResponse(
                    200,
                    {
                        "issues": [
                            {
                                "key": "USYD-1",
                                "fields": {
                                    "summary": "One",
                                    "status": {"name": "To Do"},
                                    "priority": {"name": "High"},
                                    "issuetype": {"name": "Task"},
                                    "issuelinks": [{"type": {"name": "Blocks"}, "outwardIssue": {"key": "USYD-2"}}],
                                },
                            }
                        ],
                        "nextPageToken": "tok-page-2",
                        "isLast": False,
                    },
                )
            return FakeResponse(
                200,
                {
                    "issues": [
                        {
                            "key": "USYD-2",
                            "fields": {
                                "summary": "Two",
                                "status": {"name": "In Review"},
                                "priority": {"name": "Highest"},
                                "issuetype": {"name": "Story"},
                                "issuelinks": [],
                            },
                        }
                    ],
                    "isLast": True,
                },
            )

        client = jira_client.JiraClient(make_config(), opener=opener)
        report = client.list_unresolved()
        self.assertEqual(len(seen_payloads), 2)
        self.assertTrue(seen_payloads[0]["jql"].startswith("project = USYD AND resolution IS EMPTY"))
        self.assertEqual(seen_payloads[1]["nextPageToken"], "tok-page-2")
        self.assertEqual(report["total_returned"], 2)
        self.assertTrue(report["is_last"])
        self.assertEqual(report["counts"]["status"], {"To Do": 1, "In Review": 1})
        self.assertEqual(report["counts"]["priority"], {"High": 1, "Highest": 1})
        self.assertEqual(report["counts"]["with_issue_links"], 1)

    def test_adf_helpers_and_link_summary(self):
        doc = jira_client.text_to_adf("External stable ID: USYD-T0032\nDependencies: USYD-10\n\nAcceptance criteria:\n- Private bucket\n- Signed URLs")
        text = jira_client.adf_to_text(doc)
        self.assertIn("External stable ID: USYD-T0032", text)
        self.assertIn("- Private bucket", text)

        extracted = jira_client.extract_acceptance_criteria(text)
        self.assertEqual(extracted["external_stable_id"], "USYD-T0032")
        self.assertEqual(extracted["dependencies"], "USYD-10")
        self.assertEqual(extracted["acceptance_criteria"], ["- Private bucket", "- Signed URLs"])

        links = jira_client.summarize_issue_links(
            [
                {
                    "type": {"name": "Blocks"},
                    "outwardIssue": {
                        "key": "USYD-84",
                        "fields": {"summary": "Blocked task", "status": {"name": "To Do"}},
                    },
                },
                {
                    "type": {"name": "Relates"},
                    "inwardIssue": {
                        "key": "USYD-12",
                        "fields": {"summary": "Related task", "status": {"name": "Done"}},
                    },
                },
            ]
        )
        self.assertEqual(len(links), 2)
        self.assertEqual(links[0]["direction"], "outward")
        self.assertEqual(links[0]["key"], "USYD-84")
        self.assertEqual(links[1]["direction"], "inward")
        self.assertEqual(links[1]["key"], "USYD-12")


class WriteOperationsTests(unittest.TestCase):
    def test_transition_dry_run_and_apply(self):
        requests = []

        def opener(req, timeout=30):
            requests.append((req.get_method(), req.full_url, req.data))
            if req.get_method() == "GET" and req.full_url.endswith("/transitions"):
                return FakeResponse(
                    200,
                    {
                        "transitions": [
                            {"id": "21", "name": "In Progress", "to": {"name": "In Progress"}},
                            {"id": "31", "name": "In Review", "to": {"name": "In Review"}},
                        ]
                    },
                )
            if req.get_method() == "POST" and req.full_url.endswith("/transitions"):
                return FakeResponse(204)
            if req.get_method() == "POST" and req.full_url.endswith("/comment"):
                return FakeResponse(201, {"id": "1001"})
            raise AssertionError(f"Unexpected request: {req.get_method()} {req.full_url}")

        client = jira_client.JiraClient(make_config(), opener=opener)
        dry = client.transition_issue("USYD-71", to_name="in review", comment="Checking", dry_run=True)
        self.assertTrue(dry["dry_run"])
        self.assertEqual(dry["selected_transition"]["id"], "31")
        self.assertEqual(len(requests), 1)
        self.assertEqual(requests[0][0], "GET")

        applied = client.transition_issue("USYD-71", to_name="In Review", comment="Moved", dry_run=False)
        self.assertEqual(applied["http_status"], 204)
        self.assertEqual(applied["comment_http_status"], 201)
        self.assertEqual([r[0] for r in requests], ["GET", "GET", "POST", "POST"])

    def test_comment_dry_run_and_apply(self):
        requests = []

        def opener(req, timeout=30):
            requests.append((req.get_method(), req.full_url, json.loads(req.data.decode("utf-8"))))
            return FakeResponse(201, {"id": "555"})

        client = jira_client.JiraClient(make_config(), opener=opener)
        dry = client.add_comment("USYD-71", "Hello", dry_run=True)
        self.assertTrue(dry["dry_run"])
        self.assertEqual(requests, [])
        self.assertEqual(dry["payload"]["body"]["type"], "doc")

        applied = client.add_comment("USYD-71", "Posted")
        self.assertEqual(applied["http_status"], 201)
        self.assertEqual(len(requests), 1)
        self.assertTrue(requests[0][1].endswith("/rest/api/3/issue/USYD-71/comment"))

    def test_link_pr_dry_run_and_apply_idempotent_global_id(self):
        requests = []

        def opener(req, timeout=30):
            requests.append((req.get_method(), req.full_url, json.loads(req.data.decode("utf-8"))))
            return FakeResponse(201, {"id": 99})

        client = jira_client.JiraClient(make_config(), opener=opener)
        url = "https://github.com/mykholy/usayd-delivery/pull/33"
        dry = client.link_pr("USYD-71", url, title="PR #33", summary="Jira client", dry_run=True)
        self.assertTrue(dry["dry_run"])
        self.assertEqual(requests, [])
        self.assertEqual(dry["payload"]["globalId"], f"github-pr:{url}")

        applied = client.link_pr("USYD-71", url, title="PR #33", summary="Jira client")
        self.assertEqual(applied["http_status"], 201)
        self.assertEqual(len(requests), 1)
        self.assertTrue(requests[0][1].endswith("/rest/api/3/issue/USYD-71/remotelink"))
        self.assertEqual(requests[0][2]["application"]["type"], "com.github")
        self.assertEqual(requests[0][2]["globalId"], f"github-pr:{url}")

    def test_cli_exit_codes_for_auth_error(self):
        def opener(req, timeout=30):
            raise make_http_error(401, {"errorMessages": ["Unauthorized"]})

        client = jira_client.JiraClient(make_config(), opener=opener)
        with patch("sys.stderr", new=io.StringIO()) as err:
            rc = jira_client.main(["verify"], client=client)
        self.assertEqual(rc, 2)
        self.assertIn("HTTP 401", err.getvalue())

    def test_cross_project_key_rejected_before_network(self):
        def opener(req, timeout=30):
            raise AssertionError("Network must not be called for cross-project key")

        client = jira_client.JiraClient(make_config(), opener=opener)
        with self.assertRaises(ValueError):
            client.get_issue_details("OTHER-1")
        with self.assertRaises(ValueError):
            client.add_comment("OTHER-1", "Blocked")


if __name__ == "__main__":
    unittest.main()
