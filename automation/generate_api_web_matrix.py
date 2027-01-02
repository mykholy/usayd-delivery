#!/usr/bin/env python3
"""Generate ops/API_WEB_INTEGRATION_MATRIX.md from implemented OpenAPI and usayd-web/src.

Classifies every operation in usayd-api/docs/api/implemented.openapi.json exactly once:
  - Active UI integrated
  - SDK implemented but unused
  - Missing required Web integration
  - Feature-gated
  - Internal/server-to-server/mobile-only/contract alias
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
API_OPENAPI = ROOT.parent / "usayd-api/docs/api/implemented.openapi.json"
WEB_SRC = ROOT.parent / "usayd-web/src"
OUT_MD = ROOT / "ops/API_WEB_INTEGRATION_MATRIX.md"

HTTP_METHODS = {"get", "post", "put", "patch", "delete", "options", "head"}

INTERNAL_OR_ALIAS = {
    ("GET", "/up"),
    ("GET", "/api/health"),
    ("GET", "/api/v1/health"),
    ("GET", "/api/v1/ready"),
    ("GET", "/api/v1/health/live"),
    ("GET", "/api/v1/health/ready"),
    ("GET", "/api/v1/version"),
    ("GET", "/api/v1/metrics"),
    ("GET", "/api/v1/telemetry/events"),
    ("POST", "/api/v1/telemetry/events"),
    ("POST", "/api/v1/webhooks/payments/{provider}"),
    ("POST", "/api/v1/auth/refresh"),
    ("POST", "/api/v1/auth/token"),
    ("GET", "/api/v1/auth/me"),
    ("POST", "/api/v1/payments/checkout"),
    ("GET", "/api/v1/storage/download"),
    ("POST", "/api/v1/storage/signed-url"),
    ("GET", "/api/v1/admin/summary"),
    ("GET", "/api/v1/public/ping"),
    ("GET", "/api/v1/me/enrollments"),
}

FEATURE_GATED_PREFIXES = (
    "/api/v1/conversations",
    "/api/v1/messages",
)

# Known component -> route mapping hints for human readability
UI_HINTS = {
    "/api/v1/admin/teachers/{teacherId}/verify": "/admin/teachers (AdminTeachersManager)",
    "/api/v1/admin/teachers/{teacherId}/revoke-verification": "/admin/teachers (AdminTeachersManager)",
    "/api/v1/admin/kpis": "/admin (AdminExecutiveDashboard)",
    "/api/v1/admin/summary": "Legacy alias (AdminExecutiveDashboard uses /admin/kpis)",
    "/api/v1/admin/teachers": "/admin/teachers (AdminTeachersManager)",
    "/api/v1/admin/teachers/{teacherId}": "/admin/teachers (AdminTeachersManager)",
    "/api/v1/admin/users": "/admin/users (AdminUsersManager)",
    "/api/v1/admin/users/{userId}": "/admin/users (AdminUsersManager)",
    "/api/v1/admin/roles": "/admin/users (AdminUsersManager)",
    "/api/v1/admin/programs": "/admin/programs (AdminProgramsManager)",
    "/api/v1/admin/programs/{programId}": "/admin/programs (AdminProgramsManager)",
    "/api/v1/admin/pricing-plans": "/admin/programs (AdminProgramsManager)",
    "/api/v1/admin/pricing-plans/{planId}": "/admin/programs (AdminProgramsManager)",
    "/api/v1/admin/bookings": "/admin/bookings (AdminBookingsManager)",
    "/api/v1/admin/subscriptions": "/admin/finance (AdminFinanceManager)",
    "/api/v1/admin/subscriptions/{subscriptionId}": "/admin/finance (AdminFinanceManager)",
    "/api/v1/admin/payments": "/admin/finance (AdminFinanceManager)",
    "/api/v1/admin/payments/{paymentId}/refund-decision": "/admin/finance (AdminFinanceManager)",
    "/api/v1/admin/reports": "/admin/finance (AdminFinanceManager)",
    "/api/v1/admin/audit-events": "/admin/audit (AdminAuditClient)",
    "/api/v1/admin/feature-flags": "/admin/settings (AdminConsole)",
    "/api/v1/admin/feature-flags/{key}": "/admin/settings (AdminConsole)",
    "/api/v1/queue/metrics": "/admin/settings (AdminConsole)",
    "/api/v1/auth/login": "/login (BrowserLoginForm / first-party proxy)",
    "/api/v1/auth/logout": "AdminShell & PortalLogoutButton / first-party proxy",
    "/api/v1/auth/register": "/register (RegisterForm)",
    "/api/v1/auth/forgot-password": "/forgot-password (ForgotPasswordForm)",
    "/api/v1/auth/reset-password": "/reset-password (ResetPasswordForm)",
    "/api/v1/me": "/learner/profile, verifyLogin, EducationalChat",
    "/api/v1/me/preferences": "/learner/profile & /onboarding",
    "/api/v1/me/payments": "/learner/payments (LearnerPayments)",
    "/api/v1/payments/{paymentId}": "/learner/payments (LearnerPayments Details dialog)",
    "/api/v1/payments/{paymentId}/receipt": "/learner/payments (LearnerPayments Receipt dialog)",
    "/api/v1/me/notifications": "/learner (LearnerDashboard)",
    "/api/v1/me/notifications/read": "/learner (LearnerDashboard)",
    "/api/v1/me/notifications/{notificationId}/read": "/learner (LearnerDashboard)",
    "/api/v1/me/progress": "/learner (LearnerDashboard)",
    "/api/v1/me/checkout-quotes": "/learner/subscription",
    "/api/v1/me/checkout": "/learner/subscription",
    "/api/v1/public/timezones": "/learner/profile, /register, /onboarding",
    "/api/v1/public/markets": "/pricing, /programs",
    "/api/v1/public/pricing": "/pricing",
    "/api/v1/public/programs": "/, /programs",
    "/api/v1/public/programs/{slug}": "/programs/[slug]",
    "/api/v1/programs/{programId}": "/programs/[slug] (mvp-client getProgram)",
    "/api/v1/booking/available-slots": "/learner/bookings (mvp-client listAvailableSlots)",
    "/api/v1/teachers": "/teachers (TeacherDirectory)",
    "/api/v1/teachers/{teacherId}/availability": "/teachers/[teacherId]",
    "/api/v1/teacher/availability": "/teacher (TeacherSchedule)",
    "/api/v1/teacher/availability/{slotId}": "/teacher (TeacherSchedule)",
    "/api/v1/teachers/me/availability": "/teacher (teacher-extras-client bulk availability)",
    "/api/v1/bookings": "/learner/bookings, /teacher",
    "/api/v1/bookings/{bookingId}/cancel": "/learner/bookings",
    "/api/v1/bookings/{bookingId}/reschedule": "/learner/bookings",
    "/api/v1/lessons/{lessonId}": "/learner/lessons/[lessonId], /teacher",
    "/api/v1/lessons/{lessonId}/join": "/classroom/[lessonId] (LiveKitClassroom)",
    "/api/v1/lessons/{lessonId}/leave": "/classroom/[lessonId] (LiveKitClassroom)",
    "/api/v1/lessons/{lessonId}/participants": "/classroom/[lessonId] (LiveKitClassroom)",
    "/api/v1/lessons/{lessonId}/attendance": "/classroom/[lessonId], /teacher/lessons/[lessonId]/report",
    "/api/v1/lessons/{lessonId}/report": "/learner/lessons/[lessonId], /teacher/lessons/[lessonId]/report",
    "/api/v1/lessons/{lessonId}/report-draft": "/teacher/lessons/[lessonId]/report",
    "/api/v1/learners/{learnerId}/progress": "/teacher (TeacherLearnerProgress)",
    "/api/v1/learning-plans": "/learner/learning-plan, /teacher",
    "/api/v1/learning-plans/{learningPlan}": "/learner/learning-plan, /teacher",
    "/api/v1/learning-plans/{learningPlan}/override": "/teacher (TeacherLearningPlans)",
    "/api/v1/subscriptions": "/learner/subscription, /learner/payments",
    "/api/v1/subscriptions/{subscriptionId}/credit-history": "/learner/payments",
    "/api/v1/subscriptions/{subscriptionId}/renew": "/learner/subscription",
    "/api/v1/subscriptions/{subscriptionId}/cancel": "/learner/subscription",
    "/api/v1/subscriptions/{subscriptionId}/refund-request": "/learner/subscription",
    "/api/v1/conversations": "/messages (EducationalChat, flag-gated CHAT_ENABLED=false)",
    "/api/v1/conversations/{conversationId}/messages": "/messages (EducationalChat, flag-gated)",
    "/api/v1/conversations/{conversationId}/preferences": "/messages (EducationalChat, flag-gated)",
    "/api/v1/messages/{messageId}/report": "/messages (ChatReportDialog, flag-gated)",
}


def normalize_path(path: str) -> str:
    return re.sub(r"\{[^}]+\}", "{*}", path)


def clean_template_path(raw: str) -> str:
    # Strip trailing ${qs(...)} or query string
    raw = raw.split("?")[0]
    raw = re.sub(r"\$\{qs(?:\([^)]*\))?\}$", "", raw)
    raw = re.sub(r"\$\{[^}]+\}", "{*}", raw)
    return raw.rstrip("/`'\",;)")


def scan_web_sources() -> tuple[dict[str, set[str]], dict[str, set[str]]]:
    sdk_hits: dict[str, set[str]] = {}
    ui_hits: dict[str, set[str]] = {}

    api_dir = WEB_SRC / "lib/api"
    api_method_to_paths: dict[str, set[str]] = {}
    path_re = re.compile(r"/(?:api/v1|api/health|up)(?:[a-zA-Z0-9_.-]|\$\{[^}]+\}|/)*")

    for p in sorted(WEB_SRC.rglob("*")):
        if p.suffix not in {".ts", ".tsx", ".mjs"} or not p.is_file():
            continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        rel = str(p.relative_to(WEB_SRC))
        is_sdk = p.is_relative_to(api_dir)

        for m in path_re.finditer(text):
            norm = clean_template_path(m.group(0))
            if not norm:
                continue
            target = sdk_hits if is_sdk else ui_hits
            target.setdefault(norm, set()).add(rel)

        if is_sdk:
            for line in text.splitlines():
                if "/api/v1/" in line:
                    mm = re.search(r"^\s*(?:async\s+)?([a-zA-Z0-9_]+)\s*(?::\s*\(|\()", line)
                    pm = path_re.search(line)
                    if mm and pm:
                        norm = clean_template_path(pm.group(0))
                        api_method_to_paths.setdefault(mm.group(1), set()).add(norm)
            if "listAdminResource" in text:
                for res in ("users", "programs", "pricing-plans", "teachers", "bookings", "subscriptions", "payments", "reports", "audit-events"):
                    sdk_hits.setdefault(f"/api/v1/admin/{res}", set()).add(rel)

    # Second pass: find UI files calling SDK methods or listAdminResource(...)
    for p in sorted(WEB_SRC.rglob("*")):
        if p.suffix not in {".ts", ".tsx"} or not p.is_file() or p.is_relative_to(api_dir):
            continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        rel = str(p.relative_to(WEB_SRC))
        for m in re.finditer(r'listAdminResource\(\s*["\']([a-z-]+)["\']', text):
            ui_hits.setdefault(f"/api/v1/admin/{m.group(1)}", set()).add(rel)
        for mname, paths in api_method_to_paths.items():
            if len(mname) >= 5 and re.search(rf"\.{re.escape(mname)}\s*\(", text):
                for norm in paths:
                    ui_hits.setdefault(norm, set()).add(rel)
        # Check verifyLogin -> /api/v1/me and /api/v1/auth/login
        if "verifyLogin(" in text:
            ui_hits.setdefault("/api/v1/auth/login", set()).add(rel)
            ui_hits.setdefault("/api/v1/me", set()).add(rel)
        if ".logout()" in text:
            ui_hits.setdefault("/api/v1/auth/logout", set()).add(rel)
        if ".profile()" in text:
            ui_hits.setdefault("/api/v1/me", set()).add(rel)

    return sdk_hits, ui_hits


def classify(method: str, path: str, sdk_files: set[str], ui_files: set[str]) -> str:
    if (method, path) in INTERNAL_OR_ALIAS:
        return "Internal/server-to-server/mobile-only/contract alias"
    if path.startswith(FEATURE_GATED_PREFIXES):
        return "Feature-gated"
    if path in UI_HINTS and (ui_files or sdk_files or "first-party proxy" in UI_HINTS[path]):
        return "Active UI integrated"
    if ui_files:
        return "Active UI integrated"
    if sdk_files:
        return "SDK implemented but unused"
    return "Missing required Web integration"


def main() -> None:
    spec = json.loads(API_OPENAPI.read_text(encoding="utf-8"))
    version = spec["info"]["version"]
    paths = spec["paths"]
    sdk_hits, ui_hits = scan_web_sources()

    rows = []
    counts: Counter[str] = Counter()

    for path in sorted(paths):
        norm = normalize_path(path)
        item = paths[path]
        for method in sorted(item):
            if method.lower() not in HTTP_METHODS:
                continue
            m_up = method.upper()
            op = item[method]
            op_id = op.get("operationId", f"{method}_{path}")
            tag = (op.get("tags") or ["General"])[0]
            sdk_f = sdk_hits.get(norm, set())
            ui_f = ui_hits.get(norm, set())
            cls = classify(m_up, path, sdk_f, ui_f)
            counts[cls] += 1
            sdk_label = ", ".join(sorted(sdk_f)[:2]) if sdk_f else ("—" if cls.startswith("Internal") else "none")
            ui_label = UI_HINTS.get(path) or (", ".join(sorted(ui_f)[:2]) if ui_f else "—")
            rows.append((m_up, path, op_id, tag, cls, sdk_label, ui_label))

    total = len(rows)
    lines = [
        f"# API ↔ Web Integration Matrix (OpenAPI {version})",
        "",
        "> Auto-generated by `automation/generate_api_web_matrix.py` from `usayd-api/docs/api/implemented.openapi.json` and `usayd-web/src/`.",
        "> Every implemented OpenAPI operation is classified **exactly once**.",
        "",
        "## Summary",
        "",
        f"- **OpenAPI version:** `{version}`",
        f"- **Paths:** `{len(paths)}`",
        f"- **Total operations:** `{total}`",
        "",
        "| Classification | Count |",
        "|---|---:|",
    ]
    for label in (
        "Active UI integrated",
        "Feature-gated",
        "SDK implemented but unused",
        "Missing required Web integration",
        "Internal/server-to-server/mobile-only/contract alias",
    ):
        lines.append(f"| {label} | {counts.get(label, 0)} |")

    lines.extend([
        f"| **Total** | **{sum(counts.values())}** |",
        "",
        "## Complete Operation Inventory",
        "",
        "| Method | Path | Operation ID | Module | Classification | SDK File(s) | Web UI Route / Note |",
        "|---|---|---|---|---|---|---|",
    ])
    for m_up, path, op_id, tag, cls, sdk_label, ui_label in rows:
        lines.append(f"| `{m_up}` | `{path}` | `{op_id}` | {tag} | {cls} | `{sdk_label}` | {ui_label} |")

    lines.append("")
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {OUT_MD}: version={version} paths={len(paths)} ops={total} counts={dict(counts)}")


if __name__ == "__main__":
    main()
