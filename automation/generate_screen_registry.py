#!/usr/bin/env python3
"""Repeatable generator for ops/SCREEN_DELIVERY_REGISTRY.csv (all 169 product screens).

Reads:
  - management/SCREEN_DESIGN_CATALOG.md (169 screens, canonical routes, 4 source files)
  - source_original/usayd-academy-codex-package/09_mapping/SCREEN_API_MAP.csv
  - /tmp/jira_usyd_all.json (optional live paginated Jira dump; falls back to embedded map)

Writes:
  - ops/SCREEN_DELIVERY_REGISTRY.csv
"""
from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_MD = ROOT / "management/SCREEN_DESIGN_CATALOG.md"
SCREEN_API_CSV = ROOT / "source_original/usayd-academy-codex-package/09_mapping/SCREEN_API_MAP.csv"
OUT_CSV = ROOT / "ops/SCREEN_DELIVERY_REGISTRY.csv"
JIRA_DUMP = Path("/tmp/jira_usyd_all.json")

# Verified against usayd-web post-PR #77/#78 main and usayd-api post-PR #132/#133/#134 main (OpenAPI 0.23.0 / 92 ops)
# Format: screen_id -> (actual_web_route, delivery_status, notes)
# Allowed Section 18 statuses:
#   DESIGN ONLY | BACKEND ONLY | SDK ONLY | UI PARTIAL | PR OPEN | MERGED | DEPLOYED | INTEGRATION VERIFIED
WEB_DELIVERY_STATE: dict[str, tuple[str, str, str]] = {
    # PUBLIC (12)
    "UX-PUBLIC-001": ("/", "INTEGRATION VERIFIED", "Live SSR + catalog strip + staging-only auth CTA links (production fail-closed)"),
    "UX-PUBLIC-002": ("/programs", "INTEGRATION VERIFIED", "Live AR/EN catalog strip verified on staging"),
    "UX-PUBLIC-003": ("/programs/[slug]", "INTEGRATION VERIFIED", "LiveProgramDetailPanel verified on staging"),
    "UX-PUBLIC-004": ("/pricing", "INTEGRATION VERIFIED", "Public pricing page live on staging backed by /public/markets & /public/pricing"),
    "UX-PUBLIC-005": ("/teachers", "INTEGRATION VERIFIED", "Public teacher directory merged (PR #69/#77) & live on staging; Arabic grammar fixed"),
    "UX-PUBLIC-006": ("/teachers/[teacherId]", "INTEGRATION VERIFIED", "Public teacher detail & availability merged (PR #69) & verified via admin verify/revoke API"),
    "UX-PUBLIC-007": ("/how-it-works", "INTEGRATION VERIFIED", "Live on staging (HTTP 200)"),
    "UX-PUBLIC-008": ("None", "DESIGN ONLY", "Competitions post-MVP"),
    "UX-PUBLIC-009": ("None", "BACKEND ONLY", "Assessment booking post-MVP (available-slots & bookings exist)"),
    "UX-PUBLIC-010": ("None", "DESIGN ONLY", "Static About page not built"),
    "UX-PUBLIC-011": ("/faq", "INTEGRATION VERIFIED", "Live FAQ page on staging (HTTP 200)"),
    "UX-PUBLIC-012": ("None", "DESIGN ONLY", "Legal pages pending owner legal sign-off (USYD-809)"),
    # AUTH (5)
    "UX-AUTH-001": ("/register", "INTEGRATION VERIFIED", "Live registration verified on staging (E.164 + 409/422)"),
    "UX-AUTH-002": ("None", "DESIGN ONLY", "Minors/guardian consent strictly OFF until USYD-809"),
    "UX-AUTH-003": ("/login", "INTEGRATION VERIFIED", "Staging-gated login with role-aware portal CTAs, register & forgot links (PR #78); production fail-closed"),
    "UX-AUTH-004": ("/forgot-password, /reset-password", "INTEGRATION VERIFIED", "Non-enumerating API (0.20.0, 202/202) & Web routes live on staging"),
    "UX-AUTH-005": ("/onboarding", "MERGED", "Live on staging wired to PATCH /api/v1/me/preferences & /public/timezones"),
    # LEARNER (32)
    "UX-LEARNER-001": ("/learner", "MERGED", "LearnerDashboard + progress + notifications + PortalLogoutButton (PR #78)"),
    "UX-LEARNER-002": ("/learner/profile", "MERGED", "Merged in PR #67; live route HTTP 200 on staging"),
    "UX-LEARNER-003": ("/programs", "UI PARTIAL", "Public /programs exists; learner-authenticated discovery filters pending"),
    "UX-LEARNER-004": ("None", "DESIGN ONLY", "Initial assessment post-MVP"),
    "UX-LEARNER-005": ("/teachers", "INTEGRATION VERIFIED", "Merged (PR #69/#77); requires verified_at via AdminTeachersManager"),
    "UX-LEARNER-006": ("/teachers/[teacherId]", "INTEGRATION VERIFIED", "Merged (PR #69); verified via full create->verify->discover->book->revoke cycle"),
    "UX-LEARNER-007": ("/learner/bookings", "MERGED", "LearnerBookings calendar/slots merged on main"),
    "UX-LEARNER-008": ("/learner/bookings", "MERGED", "Booking flow merged & verified via 27-step unmocked E2E"),
    "UX-LEARNER-009": ("/learner/lessons/[lessonId]", "MERGED", "LearnerLessonDetail merged (API 0.19.0 GET /lessons/{id})"),
    "UX-LEARNER-010": ("/classroom/[lessonId]", "MERGED", "LiveKitClassroom merged (recording_enabled=false); 2-adult live call pending USYD-811"),
    "UX-LEARNER-011": ("/learner/lessons/[lessonId]", "MERGED", "LearnerReport view merged & verified via 27-step E2E"),
    "UX-LEARNER-012": ("/learner/learning-plan", "MERGED", "Merged in PR #67; wired to /api/v1/learning-plans"),
    "UX-LEARNER-029": ("/learner/subscription, /learner/payments", "MERGED", "Subscription, payments, details modal (PR #78), receipts & credit history; live charging OFF (USYD-812)"),
    "UX-LEARNER-030": ("/learner", "MERGED", "In-app notifications & mark-read merged in LearnerDashboard"),
    # TEACHER (18)
    "UX-TEACHER-002": ("/teacher", "MERGED", "Teacher portal home + schedule + progress + PortalLogoutButton (PR #70/#78)"),
    "UX-TEACHER-003": ("/teacher", "MERGED", "Single & bulk availability CRUD merged (PR #70)"),
    "UX-TEACHER-004": ("/teacher", "UI PARTIAL", "TeacherSchedule lists bookings/slots; full calendar view partial"),
    "UX-TEACHER-005": ("/teacher", "MERGED", "API 0.19.0 GET /lessons/{id} integrated"),
    "UX-TEACHER-006": ("/classroom/[lessonId]", "MERGED", "ClassroomSidebar + evaluation rubric + draft/publish merged (PR #58)"),
    "UX-TEACHER-007": ("/teacher/lessons/[lessonId]/report", "MERGED", "TeacherLessonReport draft/publish + expected_revision merged"),
    "UX-TEACHER-008": ("/teacher", "MERGED", "TeacherLearnerProgress merged in PR #70"),
    "UX-TEACHER-009": ("/teacher", "MERGED", "Learner progress & plan override merged in PR #70"),
    # CHAT (flag-gated)
    "UX-CHAT-001": ("/messages", "MERGED", "EducationalChat + Start Conversation (PR #78); flag-gated CHAT_ENABLED=false pending USYD-757/785"),
    # ADMIN (41)
    "UX-ADMIN-001": ("/admin", "INTEGRATION VERIFIED", "Executive Dashboard wired to GET /api/v1/admin/kpis + AdminShell brand fix & logout (PR #68/#77)"),
    "UX-ADMIN-002": ("/admin/users", "INTEGRATION VERIFIED", "Users & Staff Manager merged (PR #68) & live route HTTP 200"),
    "UX-ADMIN-003": ("/admin/users", "MERGED", "Learner 360 in /admin/users (PR #68)"),
    "UX-ADMIN-005": ("/admin/users", "MERGED", "Roles & permissions (GET /admin/roles) in /admin/users (PR #68)"),
    "UX-ADMIN-007": ("/admin/teachers", "INTEGRATION VERIFIED", "Teachers Manager + verification_status filter + Verify/Revoke modal (PR #66/#77, API #132)"),
    "UX-ADMIN-008": ("/admin/teachers", "INTEGRATION VERIFIED", "Teacher profile edit + verification workflow (PR #66/#77, API #132)"),
    "UX-ADMIN-011": ("/admin/programs", "INTEGRATION VERIFIED", "Programs & Pricing CMS merged (PR #66) & live route HTTP 200"),
    "UX-ADMIN-015": ("/admin/bookings", "INTEGRATION VERIFIED", "Bookings & Live Lessons Ops merged (PR #66) & live route HTTP 200"),
    "UX-ADMIN-016": ("/admin/bookings", "MERGED", "Live lessons monitor in /admin/bookings (PR #66)"),
    "UX-ADMIN-018": ("/admin/bookings", "MERGED", "Attendance & makeups in /admin/bookings (PR #66)"),
    "UX-ADMIN-019": ("/admin/finance", "INTEGRATION VERIFIED", "Finance, Subscriptions & Sandbox Refunds merged (PR #66) & live route HTTP 200"),
    "UX-ADMIN-020": ("/admin/programs", "INTEGRATION VERIFIED", "Pricing plans CRUD in /admin/programs (PR #66)"),
    "UX-ADMIN-039": ("/admin/finance", "MERGED", "Finance/KPI view in /admin/finance (PR #66)"),
    "UX-ADMIN-040": ("/admin/audit", "INTEGRATION VERIFIED", "Audit Trail page merged (PR #68) & live route HTTP 200"),
    "UX-ADMIN-041": ("/admin/settings", "INTEGRATION VERIFIED", "Feature flags & queue metrics merged (PR #68) & live route HTTP 200"),
}


def load_catalog() -> list[dict]:
    rows = []
    for line in CATALOG_MD.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| UX-"):
            continue
        parts = [p.strip() for p in line.strip("|").split("|")]
        if len(parts) < 5:
            continue
        sid, name, route, module, files_col = parts[:5]
        m_spec = re.search(r"\[Spec\]\(([^)]+)\)", files_col)
        m_can = re.search(r"\[Canvas\]\(([^)]+)\)", files_col)
        m_ar = re.search(r"\[AR\]\(([^)]+)\)", files_col)
        m_en = re.search(r"\[EN\]\(([^)]+)\)", files_col)
        rows.append(
            {
                "screen_id": sid,
                "screen_name": name,
                "canonical_route": route.strip("`"),
                "module": module,
                "spec_path": (m_spec.group(1) if m_spec else "").replace("../", ""),
                "canvas_path": (m_can.group(1) if m_can else "").replace("../", ""),
                "html_ar_path": (m_ar.group(1) if m_ar else "").replace("../", ""),
                "html_en_path": (m_en.group(1) if m_en else "").replace("../", ""),
            }
        )
    return rows


def load_api_map() -> dict[str, list[str]]:
    res: dict[str, list[str]] = {}
    with SCREEN_API_CSV.open(encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            sid = row["screen_id"].strip()
            call = f"{row['method'].strip()} {row['path_as_referenced'].strip()}"
            res.setdefault(sid, [])
            if call not in res[sid]:
                res[sid].append(call)
    return res


def load_jira_map() -> dict[str, str]:
    out: dict[str, str] = {}
    if OUT_CSV.exists():
        with OUT_CSV.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                sid = (row.get("screen_id") or "").strip()
                jkey = (row.get("jira_key") or "").strip()
                if sid and jkey:
                    out[sid] = jkey
    if not JIRA_DUMP.exists():
        return out
    issues = json.loads(JIRA_DUMP.read_text(encoding="utf-8"))["issues"]
    by_ux: dict[str, list[tuple[str, str, str]]] = {}
    for i in issues:
        s = i["fields"]["summary"]
        if "DUPLICATE" in s:
            continue
        if m := re.search(r"(UX-[A-Z]+-\d{3})", s):
            by_ux.setdefault(m.group(1), []).append((i["key"], i["fields"]["status"]["name"], s))
    for sid, items in by_ux.items():
        # Prefer Next.js production screen ticket for web screens
        web_items = [x for x in items if "Next.js" in x[2]]
        chosen = web_items[0] if web_items else items[0]
        out[sid] = f"{chosen[0]} ({chosen[1]})"
    return out


def main() -> None:
    catalog = load_catalog()
    assert len(catalog) == 169, f"Expected 169 screens, got {len(catalog)}"
    api_map = load_api_map()
    jira_map = load_jira_map()

    counts: Counter[str] = Counter()
    with OUT_CSV.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(
            [
                "screen_id",
                "screen_name",
                "category",
                "module",
                "canonical_route",
                "actual_web_route",
                "jira_key",
                "api_operations",
                "status",
                "spec_path",
                "canvas_path",
                "html_ar_path",
                "html_en_path",
                "notes",
            ]
        )
        for row in catalog:
            sid = row["screen_id"]
            cat = sid.split("-")[1]  # PUBLIC, AUTH, LEARNER, TEACHER, ADMIN, GLOB, VPC, SUP, ENG, MOBILE
            api_ops = "; ".join(api_map.get(sid, [])) or "Static / none"
            jkey = jira_map.get(sid, "")

            if cat == "MOBILE":
                actual_route = "N/A (usayd-flutter read-only)"
                status = "DESIGN ONLY"
                notes = "Mobile screen owned by usayd-flutter (strictly read-only; reference only)"
            elif sid in WEB_DELIVERY_STATE:
                actual_route, status, notes = WEB_DELIVERY_STATE[sid]
            else:
                actual_route = "None"
                status = "DESIGN ONLY"
                notes = "Post-MVP / unimplemented on usayd-web main (f83a5e8)"

            counts[status] += 1
            w.writerow(
                [
                    sid,
                    row["screen_name"],
                    cat,
                    row["module"],
                    row["canonical_route"],
                    actual_route,
                    jkey,
                    api_ops,
                    status,
                    row["spec_path"],
                    row["canvas_path"],
                    row["html_ar_path"],
                    row["html_en_path"],
                    notes,
                ]
            )

    print(f"Generated {OUT_CSV} with {len(catalog)} screens:")
    for k, v in sorted(counts.items()):
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
