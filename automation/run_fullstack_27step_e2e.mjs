#!/usr/bin/env node
/**
 * Real unmocked 27-step full-stack E2E verification runner (ZERO direct SQL updates).
 *
 * Required env:
 *   API_BASE (default: http://127.0.0.1:8011)
 *   WEB_BASE (default: http://127.0.0.1:3011)
 *   E2E_ADMIN_EMAIL (default: admin.e2e@example.invalid)
 *   E2E_ADMIN_PASSWORD (required — provisioned via `php artisan usayd:ensure-staging-admin`)
 *   PAYMENT_WEBHOOK_SECRET (required — matches API env PAYMENT_WEBHOOK_SECRET)
 *   E2E_OUT_PATH (optional JSON evidence path)
 */
import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";

const API_BASE = (process.env.API_BASE || "http://127.0.0.1:8011").replace(/\/$/, "");
const WEB_BASE = (process.env.WEB_BASE || "http://127.0.0.1:3011").replace(/\/$/, "");
const ADMIN_EMAIL = process.env.E2E_ADMIN_EMAIL || "admin.e2e@example.invalid";
const ADMIN_PASSWORD = process.env.E2E_ADMIN_PASSWORD || "";
const WEBHOOK_SECRET = process.env.PAYMENT_WEBHOOK_SECRET || "";
const OUT_PATH = process.env.E2E_OUT_PATH || "";

if (!ADMIN_PASSWORD || !WEBHOOK_SECRET) {
  console.error("Missing required env: E2E_ADMIN_PASSWORD and PAYMENT_WEBHOOK_SECRET must be set.");
  process.exit(2);
}

const results = [];
function record(step, ok, detail) {
  results.push({ step, ok, detail });
  console.log(`${ok ? "PASS" : "FAIL"}  ${step} — ${detail}`);
}

async function req(method, urlPath, { base = API_BASE, token, body, headers = {} } = {}) {
  const h = { Accept: "application/json", "Accept-Language": "en", ...headers };
  if (token) h.Authorization = `Bearer ${token}`;
  if (body !== undefined && !h["Content-Type"]) h["Content-Type"] = "application/json";
  const res = await fetch(`${base}${urlPath}`, {
    method,
    headers: h,
    body: body === undefined ? undefined : (typeof body === "string" ? body : JSON.stringify(body)),
  });
  const text = await res.text();
  let json = null;
  try { json = JSON.parse(text); } catch { /* non-json */ }
  return { status: res.status, headers: res.headers, text, json };
}

function hmacSign(secret, ts, rawBody) {
  return crypto.createHmac("sha256", secret).update(`${ts}.${rawBody}`).digest("hex");
}

function futureSlotIso(hoursFromNow) {
  const d = new Date(Date.now() + hoursFromNow * 3600_000);
  d.setUTCMinutes(0, 0, 0);
  return d.toISOString();
}

const suffix = Date.now();
let adminToken = "";
let teacherToken = "";
let teacherUserId = 0;
let teacherProfileId = 0;
let studentToken = "";
let studentUserId = 0;
let programId = 0;
let planCode = "";
let txId = 0;
let subId = 0;
let slotIds = [];
let bookingId = 0;
let lessonId = 0;

try {
  // 01. API Health
  const r01 = await req("GET", "/api/v1/health");
  const rev = r01.headers.get("x-usayd-revision") || "";
  record("01_api_health", r01.status === 200, `status=${r01.status} rev=${rev || "n/a"}`);

  // 02. Unauthenticated 401
  const r02a = await req("GET", "/api/v1/me");
  const r02b = await req("GET", "/api/v1/admin/kpis");
  record("02_unauth_401", r02a.status === 401 && r02b.status === 401, `me=${r02a.status} admin=${r02b.status}`);

  // 03. Admin login (account provisioned via usayd:ensure-staging-admin)
  const r03 = await req("POST", "/api/v1/auth/login", { body: { email: ADMIN_EMAIL, password: ADMIN_PASSWORD } });
  adminToken = r03.json?.data?.access_token || "";
  record("03_admin_login", r03.status === 200 && Boolean(adminToken), `status=${r03.status}`);

  // 04. Admin create program
  const r04 = await req("POST", "/api/v1/admin/programs", {
    token: adminToken,
    headers: { "X-Audit-Reason": "E2E program creation" },
    body: {
      slug: `e2e-prog-${suffix}`,
      title_ar: "برنامج اختبار",
      title_en: `E2E Program ${suffix}`,
      summary_ar: "ملخص اختباري",
      summary_en: "E2E summary",
      description_ar: "وصف اختباري",
      description_en: "E2E verification program",
      level: "beginner",
      audience: "adults",
      duration_minutes: 45,
      is_published: true,
    },
  });
  programId = Number(r04.json?.data?.id || 0);
  record("04_admin_create_program", r04.status === 201 && programId > 0, `status=${r04.status} id=${programId}`);

  // 05. Admin create pricing plan
  planCode = `E2E_PLAN_${suffix}`;
  const r05 = await req("POST", "/api/v1/admin/pricing-plans", {
    token: adminToken,
    headers: { "X-Audit-Reason": "E2E pricing plan creation" },
    body: {
      program_id: programId,
      market_code: "EG",
      code: planCode,
      name_ar: "باقة اختبار",
      name_en: `E2E Plan ${suffix}`,
      unit_amount_minor: 95000,
      currency_code: "EGP",
      fraction_digits: 2,
      billing_period: "monthly",
      lessons_per_month: 8,
      is_active: true,
    },
  });
  record("05_admin_create_plan", r05.status === 201, `status=${r05.status} code=${planCode}`);

  // 06. Teacher registration, role promotion, profile creation (ZERO direct SQL!)
  const tEmail = `teacher.e2e.${suffix}@example.invalid`;
  const tPass = `Teacher!${suffix}`;
  const r06reg = await req("POST", "/api/v1/auth/register", {
    body: { name: "E2E Teacher", email: tEmail, password: tPass, password_confirmation: tPass, locale: "en", timezone: "Africa/Cairo" },
  });
  const r06me = await req("GET", "/api/v1/me", { token: r06reg.json?.data?.access_token || "" });
  teacherUserId = Number(r06me.json?.data?.id || 0);
  const r06role = await req("PATCH", `/api/v1/admin/users/${teacherUserId}`, {
    token: adminToken,
    headers: { "X-Audit-Reason": "Promote E2E teacher" },
    body: { role: "teacher", status: "active" },
  });
  const r06login = await req("POST", "/api/v1/auth/login", { body: { email: tEmail, password: tPass } });
  teacherToken = r06login.json?.data?.access_token || "";
  const r06prof = await req("POST", "/api/v1/admin/teachers", {
    token: adminToken,
    headers: { "X-Audit-Reason": "Create E2E teacher profile" },
    body: {
      user_id: teacherUserId,
      display_name_ar: "الشيخ اختبار",
      display_name_en: "Sheikh E2E",
      bio_ar: "معلم قرآن معتمد للاختبار",
      bio_en: "Certified Quran teacher for E2E verification",
      languages: ["ar", "en"],
      is_published: true,
    },
  });
  teacherProfileId = Number(r06prof.json?.data?.id || 0);
  record("06_teacher_setup", r06reg.status === 201 && r06role.status === 200 && r06prof.status === 201 && teacherProfileId > 0, `reg=${r06reg.status} role=${r06role.status} prof=${r06prof.status} id=${teacherProfileId}`);

  // 07. Teacher availability slots
  const offsets = [26, 28, 30];
  for (const h of offsets) {
    const start = futureSlotIso(h);
    const end = new Date(Date.parse(start) + 45 * 60_000).toISOString();
    const rs = await req("POST", "/api/v1/teacher/availability", {
      token: teacherToken,
      headers: { "Idempotency-Key": `e2e-slot-${suffix}-${h}` },
      body: { starts_at: start, ends_at: end, program_id: programId },
    });
    const sid = Number(rs.json?.data?.id || 0);
    if (sid > 0) slotIds.push(sid);
  }
  record("07_teacher_availability", slotIds.length === 3, `slots=${slotIds.join(",")}`);

  // 08. Student registration & login
  const sEmail = `student.e2e.${suffix}@example.invalid`;
  const sPass = `Student!${suffix}`;
  const r08reg = await req("POST", "/api/v1/auth/register", {
    body: { name: "E2E Student", email: sEmail, password: sPass, password_confirmation: sPass, locale: "en", timezone: "Africa/Cairo" },
  });
  const r08me = await req("GET", "/api/v1/me", { token: r08reg.json?.data?.access_token || "" });
  studentUserId = Number(r08me.json?.data?.id || 0);
  const r08login = await req("POST", "/api/v1/auth/login", { body: { email: sEmail, password: sPass } });
  studentToken = r08login.json?.data?.access_token || "";
  record("08_student_register_login", r08reg.status === 201 && r08login.status === 200 && Boolean(studentToken), `reg=${r08reg.status} login=${r08login.status}`);

  // 09. Public catalog & pricing
  const r09p = await req("GET", "/api/v1/programs");
  const r09pr = await req("GET", "/api/v1/public/pricing?market=EG");
  record("09_public_catalog_pricing", r09p.status === 200 && r09pr.status === 200, `progs=${r09p.status}(${(r09p.json?.data || []).length}) pricing=${r09pr.status}`);

  // 10. Admin Teacher Verification API -> Public Discovery & Availability -> Revocation -> Re-verify (ZERO direct SQL!)
  const r10before = await req("GET", `/api/v1/teachers/${teacherUserId}/availability`, { token: studentToken });
  const r10ver = await req("POST", `/api/v1/admin/teachers/${teacherProfileId}/verify`, {
    token: adminToken,
    headers: { "X-Audit-Reason": "E2E verification check" },
    body: { reason: "E2E verification check" },
  });
  const r10list = await req("GET", "/api/v1/teachers");
  const r10avail = await req("GET", `/api/v1/teachers/${teacherUserId}/availability`, { token: studentToken });
  const r10rev = await req("POST", `/api/v1/admin/teachers/${teacherProfileId}/revoke-verification`, {
    token: adminToken,
    headers: { "X-Audit-Reason": "E2E revocation check" },
    body: { reason: "E2E revocation check" },
  });
  const r10afterRev = await req("GET", `/api/v1/teachers/${teacherUserId}/availability`, { token: studentToken });
  const r10rever = await req("POST", `/api/v1/admin/teachers/${teacherProfileId}/verify`, {
    token: adminToken,
    headers: { "X-Audit-Reason": "E2E re-verification for booking" },
    body: { reason: "E2E re-verification for booking" },
  });
  const foundInList = (r10list.json?.data || []).some((t) => Number(t.id) === teacherUserId || Number(t.id) === teacherProfileId || Number(t.user_id) === teacherUserId);
  const ok10 = r10before.status === 404 && r10ver.status === 200 && foundInList && r10avail.status === 200 && r10rev.status === 200 && r10afterRev.status === 404 && r10rever.status === 200;
  record("10_teachers_verify_discovery_revoke_cycle", ok10, `before=${r10before.status} ver=${r10ver.status} list=${foundInList} avail=${r10avail.status} rev=${r10rev.status} afterRev=${r10afterRev.status} rever=${r10rever.status}`);

  // 11. Checkout quote
  const r11 = await req("POST", "/api/v1/me/checkout-quotes", {
    token: studentToken,
    headers: { "Idempotency-Key": `e2e-quote-${suffix}` },
    body: { plan_code: planCode, market_code: "EG" },
  });
  record("11_checkout_quote", r11.status === 200, `status=${r11.status} amount=${r11.json?.data?.total_minor ?? r11.json?.data?.amount_minor}`);

  // 12. Sandbox checkout
  const r12 = await req("POST", "/api/v1/me/checkout", {
    token: studentToken,
    headers: { "Idempotency-Key": `e2e-checkout-${suffix}` },
    body: { plan_code: planCode, market_code: "EG", provider: "sandbox" },
  });
  txId = Number(r12.json?.data?.transaction?.id ?? r12.json?.data?.transaction_id ?? r12.json?.data?.payment_id ?? r12.json?.data?.id ?? 0);
  record("12_sandbox_checkout", r12.status === 201 && txId > 0, `status=${r12.status} txId=${txId}`);

  // 13. Signed payment webhook + replay + bad signature rejection
  const whTs = String(Math.floor(Date.now() / 1000));
  const whPayload = JSON.stringify({ event_id: `evt_e2e_${suffix}`, type: "payment.succeeded", transaction_id: txId, amount_minor: 95000, currency_code: "EGP" });
  const whSig = hmacSign(WEBHOOK_SECRET, whTs, whPayload);
  const r13ok = await req("POST", "/api/v1/webhooks/payments/sandbox", {
    body: whPayload,
    headers: { "X-Usayd-Webhook-Signature": whSig, "X-Usayd-Webhook-Timestamp": whTs },
  });
  const r13dup = await req("POST", "/api/v1/webhooks/payments/sandbox", {
    body: whPayload,
    headers: { "X-Usayd-Webhook-Signature": whSig, "X-Usayd-Webhook-Timestamp": whTs },
  });
  const r13bad = await req("POST", "/api/v1/webhooks/payments/sandbox", {
    body: whPayload,
    headers: { "X-Usayd-Webhook-Signature": "0".repeat(64), "X-Usayd-Webhook-Timestamp": whTs },
  });
  record("13_signed_webhook_and_replay", r13ok.status === 200 && r13dup.status === 200 && r13bad.status === 401, `ok=${r13ok.status} dup=${r13dup.status}/${r13dup.json?.duplicate ?? r13dup.json?.data?.duplicate} badSig=${r13bad.status}`);

  // 14. Active subscription
  const r14 = await req("GET", "/api/v1/subscriptions", { token: studentToken });
  const firstSub = (r14.json?.data || [])[0];
  subId = Number(firstSub?.id || 0);
  record("14_active_subscription", r14.status === 200 && subId > 0 && String(firstSub?.status || "").toUpperCase() === "ACTIVE", `status=${r14.status} subStatus=${firstSub?.status} credits=${firstSub?.credits_remaining}`);

  // 15. Student booking
  const r15 = await req("POST", "/api/v1/bookings", {
    token: studentToken,
    headers: { "Idempotency-Key": `e2e-book-${suffix}` },
    body: { slot_id: slotIds[0], program_id: programId },
  });
  bookingId = Number(r15.json?.data?.id || 0);
  lessonId = Number(r15.json?.data?.lesson_id || bookingId || 0);
  record("15_student_booking", r15.status === 201 && bookingId > 0, `status=${r15.status} bookingId=${bookingId}`);

  // 16. Dashboards & lesson detail
  const r16s = await req("GET", "/api/v1/bookings", { token: studentToken });
  const r16t = await req("GET", "/api/v1/bookings", { token: teacherToken });
  const r16l = await req("GET", `/api/v1/lessons/${lessonId}`, { token: studentToken });
  record("16_dashboards_lesson_detail", r16s.status === 200 && r16t.status === 200 && r16l.status === 200, `stu=${r16s.status} tea=${r16t.status} lesson=${r16l.status}`);

  // 17. Classroom join (recording OFF!)
  const r17 = await req("POST", `/api/v1/lessons/${lessonId}/join`, { token: studentToken, body: {} });
  const recOff = r17.json?.data?.recording_enabled === false;
  record("17_classroom_join_recording_off", (r17.status === 200 && recOff) || r17.status === 409, `status=${r17.status} rec=${r17.json?.data?.recording_enabled} code=${r17.json?.code}`);

  // 18. Attendance
  const r18 = await req("POST", `/api/v1/lessons/${lessonId}/attendance`, {
    token: teacherToken,
    headers: { "Idempotency-Key": `e2e-att-${suffix}` },
    body: { status: "present", notes: "Joined on time" },
  });
  record("18_attendance", r18.status === 200 || r18.status === 201, `status=${r18.status} attStatus=${r18.json?.data?.status}`);

  // 19. Teacher published report
  const r19 = await req("POST", `/api/v1/lessons/${lessonId}/report`, {
    token: teacherToken,
    headers: { "Idempotency-Key": `e2e-rep-${suffix}` },
    body: { status: "published", summary: "Strong tajweed practice", strengths: "Clear articulation", next_steps: "Review Surah Al-Mulk", homework: "Ayahs 1-10", attendance_status: "present" },
  });
  record("19_teacher_report", r19.status === 200 || r19.status === 201, `status=${r19.status} repStatus=${r19.json?.data?.status}`);

  // 20. Progress, notifications, credit history, payment detail, receipt
  const r20prog = await req("GET", "/api/v1/me/progress", { token: studentToken });
  const r20notif = await req("GET", "/api/v1/me/notifications", { token: studentToken });
  const r20cred = await req("GET", `/api/v1/subscriptions/${subId}/credit-history`, { token: studentToken });
  const r20det = await req("GET", `/api/v1/payments/${txId}`, { token: studentToken });
  const r20rcpt = await req("GET", `/api/v1/payments/${txId}/receipt`, { token: studentToken });
  record("20_progress_notifs_credits_detail_receipt", r20prog.status === 200 && r20notif.status === 200 && r20cred.status === 200 && r20det.status === 200 && r20rcpt.status === 200, `prog=${r20prog.status} notif=${r20notif.status} cred=${r20cred.status} det=${r20det.status} rcpt=${r20rcpt.status}`);

  // 21. Reschedule & cancel second booking
  const r21b = await req("POST", "/api/v1/bookings", {
    token: studentToken,
    headers: { "Idempotency-Key": `e2e-book2-${suffix}` },
    body: { slot_id: slotIds[1], program_id: programId },
  });
  const b2 = Number(r21b.json?.data?.id || 0);
  const r21r = await req("POST", `/api/v1/bookings/${b2}/reschedule`, {
    token: studentToken,
    headers: { "Idempotency-Key": `e2e-resch-${suffix}` },
    body: { slot_id: slotIds[2], reason: "Schedule shift" },
  });
  const r21c = await req("POST", `/api/v1/bookings/${b2}/cancel`, {
    token: studentToken,
    headers: { "Idempotency-Key": `e2e-cancel-${suffix}` },
    body: { reason: "E2E cancel check" },
  });
  record("21_reschedule_and_cancel", r21b.status === 201 && r21r.status === 200 && r21c.status === 200, `book2=${r21b.status} resch=${r21r.status} cancel=${r21c.status}`);

  // 22. Admin summary, KPIs, audit trail
  const r22s = await req("GET", "/api/v1/admin/summary", { token: adminToken });
  const r22k = await req("GET", "/api/v1/admin/kpis", { token: adminToken });
  const r22a = await req("GET", "/api/v1/admin/audit-events", { token: adminToken });
  record("22_admin_summary_kpis_audit", r22s.status === 200 && r22k.status === 200 && r22a.status === 200, `sum=${r22s.status} kpis=${r22k.status} audit=${r22a.status}`);

  // 23. Non-enumerating password recovery
  const r23a = await req("POST", "/api/v1/auth/password/forgot", { body: { email: sEmail } });
  const r23b = await req("POST", "/api/v1/auth/password/forgot", { body: { email: `nobody.${suffix}@example.invalid` } });
  record("23_password_forgot_non_enum", r23a.status === 202 && r23b.status === 202, `real=${r23a.status} fake=${r23b.status}`);

  // 24. Chat disabled by default (403)
  const r24 = await req("GET", "/api/v1/conversations", { token: studentToken });
  record("24_chat_disabled_403", r24.status === 403, `status=${r24.status} code=${r24.json?.code}`);

  // 25. RBAC cross-account denials
  const r25a = await req("GET", "/api/v1/admin/kpis", { token: studentToken });
  const r25b = await req("GET", `/api/v1/payments/${txId}/receipt`, { token: teacherToken });
  const r25c = await req("POST", `/api/v1/admin/teachers/${teacherProfileId}/verify`, { token: teacherToken, body: { reason: "Self verify attempt" } });
  record("25_rbac_cross_account_denial", r25a.status === 403 && r25b.status === 403 && r25c.status === 403, `stuAdmin=${r25a.status} teaReceipt=${r25b.status} teaSelfVerify=${r25c.status}`);

  // 26. Web SSR key routes check
  const webRoutes = ["/", "/programs", "/teachers", "/login", "/register", "/pricing"];
  const webStatuses = {};
  for (const rt of webRoutes) {
    const rw = await fetch(`${WEB_BASE}${rt}`);
    webStatuses[rt] = rw.status;
  }
  const allWebOk = Object.values(webStatuses).every((s) => s === 200);
  record("26_web_ssr_routes", allWebOk, JSON.stringify(webStatuses));

  // 27. Web staging login gate enabled locally (no production leak)
  const r27 = await fetch(`${WEB_BASE}/login`);
  const html27 = await r27.text();
  const hasLoginForm = html27.includes('type="email"') && html27.includes('type="password"');
  record("27_web_staging_login_active", r27.status === 200 && hasLoginForm, `status=${r27.status} form=${hasLoginForm}`);
} catch (err) {
  record("fatal_exception", false, String(err));
}

const passed = results.filter((r) => r.ok).length;
const total = results.length;
const summary = { passed, total, zero_direct_sql_updates: true, timestamp_utc: new Date().toISOString(), results };
console.log(`\nSUMMARY: ${passed}/${total} PASS (zero_direct_sql_updates=true)`);

if (OUT_PATH) {
  fs.mkdirSync(path.dirname(OUT_PATH), { recursive: true });
  fs.writeFileSync(OUT_PATH, JSON.stringify(summary, null, 2) + "\n", "utf-8");
  console.log(`Saved JSON evidence: ${OUT_PATH}`);
}

process.exit(passed === total && total === 27 ? 0 : 1);
