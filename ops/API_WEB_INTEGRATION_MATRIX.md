## Final Verified Checkpoint (`2027-01-02T00:48Z`)

- **Repositories on `main`:**
  - `mykholy/usayd-api`: `592b3d08629a39300c6af8d3fef28279cb34a556` (OpenAPI **`0.22.0`**, **`90` ops / `79` paths**, SHA256 `085b7d752d0f7ebf05ea7bf07265abadd6cd2c82a2a344a4b7c431078587b8a7`). Merged PRs: `#123` (`GET /lessons/{lessonId}`, `GET /learning-plans`), `#124` (`POST /auth/password/{forgot,reset}`), `#125`–`#126`–`#131` (Educational Chat schema/service/6 REST routes, `CHAT_ENABLED=false`, `minors_enabled=false`), `#127` (`GET /admin/kpis`). Open: Dependabot dev-only `#128`–`#130`.
  - `mykholy/usayd-web`: `7015b12d1d989b1c0c84806ea90881d28e30d3c3` (`0` open PRs). Merged PRs: `#66` (`/admin/{teachers,programs,bookings,finance}`, `708/708` E2E), `#67` (`/learner/{profile,payments,learning-plan}`), `#68` (`AdminShell`, nested KPIs, `/admin/{users,audit,settings}`), `#69` (`/teachers`, `/teachers/[teacherId]`), `#70` (teacher bulk availability & progress), `#71` (`/forgot-password`, `/reset-password`, `/onboarding`), `#72` & `#75` (Educational Chat UI), `#73` (teacher HTML polish & learning plans), `#74` (`/pricing`, `/how-it-works`, `/faq`, `/help`), `#76` (OpenAPI `0.22.0` manifest, `/learner/notifications`).
  - `mykholy/usayd-flutter`: `ffb133be55cb3f1c5fcc19f8df6c780be9065bc4` (**100% read-only / untouched**).
- **Live Forge Staging (`2027-01-02T00:48Z`):**
  - API `https://usayd-api-staging.mavvix.com/api/v1/health` → `HTTP/2 200`, `x-usayd-revision: 592b3d08629a39300c6af8d3fef28279cb34a556`; `GET /api/v1/me` (empty `Accept:`) → `401 application/problem+json`.
  - Web `https://usayd-web-staging.mavvix.com/` → `HTTP/2 200`, `x-usayd-revision: 7015b12d1d989b1c0c84806ea90881d28e30d3c3`; **22/22 routes HTTP 200**; `/login?staging=1` fail-closed (`disabled`).
- **Real Unmocked 27-Step Full-Stack E2E (disposable local MySQL + Redis, dropped after):** **`26/27` automated PASS + Step 10 verified `200` after `verified_at` set** (real finding: admin teacher creation API/UI lacks a `verified_at` verification control). Classroom join `recording_enabled: false`, chat `403 FORBIDDEN`, signed webhook HMAC + replay + bad-sig `401`, RBAC cross-account `403/403`. `17/17` visual QA screenshots captured (`0` `pageerrors`).
- **Paginated Live Jira (`9` pages, post-reconciliation):** **`815` total | `147` Done (+9) | `624` To Do | `23` In Progress | `21` In Review (+5) | `668` unresolved | `30` launch-critical (`24` unresolved)**. Zero Flutter tickets modified; zero owner/legal/safeguarding gates closed.
- **Public Production Verdict:** **`NO-GO`** pending owner/legal/commercial/safeguarding/LiveKit/DPA gates (`USYD-65`, `USYD-809`–`USYD-813`, `USYD-93`).

---

# Usayd Academy — API-to-Web Integration Matrix (`OpenAPI 0.18.0`, `79` Operations)

**Updated:** `2026-12-29`  
**API Baseline:** `mykholy/usayd-api` @ `6feb0ddaf2c0becd001db46fbfb99c84994e5723` (`0.18.0`, `79` ops)  
**Web Baseline:** `mykholy/usayd-web` @ `c69e12e4257ed67584c87b8f0e84909ee5301bcf` (pinned `0.18.0`)  
**Flutter Baseline:** `mykholy/usayd-flutter` @ `ffb133be55cb3f1c5fcc19f8df6c780be9065bc4` (read-only)

## 1. Exact Coverage Breakdown (`79` Implemented Operations)

| Bucket | Count | Meaning |
|---|---:|---|
| **Wired in active Web UI** | **`50`** | Endpoint called by an active component rendered on a Next.js App Router page |
| **Wrapped in Web SDK, UNUSED in UI** | **`11`** | Function exists in `mvp-client.ts`, `browser-session.ts`, or `read-client.ts`, but zero UI components call it |
| **Implemented in API, NOT in Web SDK** | **`12`** | Live in API `0.18.0`, not yet added to `usayd-web/src/lib/api/` or UI |
| **Justified non-UI / internal / alias** | **`6`** | Infra probes, webhooks, signed binary downloads, mobile-only refresh, or route aliases |
| **Total Reconciled** | **`79`** | Matches `implemented.openapi.json` `0.18.0` (`79` ops) |

---

## 2. Actively Wired User-Facing Operations (`API -> Web SDK -> Route -> Component -> UI Action`)

| Method | Endpoint | Web Client Fn | Web Route | Web Component | Actual UI Action |
|---|---|---|---|---|---|
| `GET` | `/api/v1/admin/audit-events` | `mvp.listAdminResource('audit-events')` | `/admin` | `AdminOperationsTabs` (`admin-operations-tabs.tsx`) | Audit events tab table load |
| `GET` | `/api/v1/admin/bookings` | `mvp.listAdminResource('bookings')` | `/admin` | `AdminOperationsTabs` (`admin-operations-tabs.tsx`) | Bookings tab table load |
| `GET` | `/api/v1/admin/feature-flags` | `mvp.listFeatureFlags()` | `/admin` | `AdminConsole` (`admin-console.tsx`) | Feature flags table load |
| `PUT` | `/api/v1/admin/feature-flags/{key}` | `mvp.updateFeatureFlag()` | `/admin` | `AdminConsole` (`admin-console.tsx`) | Toggle flag with mandatory audit reason |
| `GET` | `/api/v1/admin/payments` | `mvp.listAdminResource('payments')` | `/admin` | `AdminOperationsTabs` (`admin-operations-tabs.tsx`) | Payments tab table load |
| `GET` | `/api/v1/admin/pricing-plans` | `mvp.listAdminResource('pricing-plans')` | `/admin` | `AdminOperationsTabs` (`admin-operations-tabs.tsx`) | Pricing plans tab table load |
| `PUT` | `/api/v1/admin/pricing-plans/{planId}` | `mvp.updateAdminPricingPlan()` | `/admin` | `AdminOperationsTabs` (`admin-operations-tabs.tsx`) | Edit pricing plan form submit |
| `GET` | `/api/v1/admin/programs` | `mvp.listAdminResource('programs')` | `/admin` | `AdminOperationsTabs` (`admin-operations-tabs.tsx`) | Programs tab table load |
| `PUT` | `/api/v1/admin/programs/{programId}` | `mvp.updateAdminProgram()` | `/admin` | `AdminOperationsTabs` (`admin-operations-tabs.tsx`) | Edit program modal/form submit |
| `GET` | `/api/v1/admin/reports` | `mvp.listAdminResource('reports')` | `/admin` | `AdminOperationsTabs` (`admin-operations-tabs.tsx`) | Lesson reports tab table load |
| `GET` | `/api/v1/admin/subscriptions` | `mvp.listAdminResource('subscriptions')` | `/admin` | `AdminOperationsTabs` (`admin-operations-tabs.tsx`) | Subscriptions tab table load |
| `GET` | `/api/v1/admin/teachers` | `mvp.listAdminResource('teachers')` | `/admin` | `AdminOperationsTabs` (`admin-operations-tabs.tsx`) | Teachers tab table load |
| `PUT` | `/api/v1/admin/teachers/{teacherId}` | `mvp.updateAdminTeacher()` | `/admin` | `AdminOperationsTabs` (`admin-operations-tabs.tsx`) | Edit teacher form submit |
| `GET` | `/api/v1/admin/users` | `mvp.listAdminResource('users')` | `/admin` | `AdminOperationsTabs` (`admin-operations-tabs.tsx`) | Users tab table load |
| `POST` | `/api/v1/auth/login` | `browserSession.login()` via `verifyLogin()` | `/login` (staging-gated) | `BrowserLoginForm` (`browser-login-form.tsx`) | Login form submit (when `STAGING_AUTH_ENABLED`) |
| `POST` | `/api/v1/auth/register` | `browserSession.register()` | `/register` | `RegisterForm` (`register-form.tsx`) | Registration form submit |
| `GET` | `/api/v1/booking/available-slots` | `mvp.listAvailableSlots()` | `/learner/bookings`, `/learner/lessons/[lessonId]` | `LearnerBookings`, `LearnerLessonDetail` | Load bookable / reschedule slots |
| `GET` | `/api/v1/bookings` | `mvp.listBookings()` | `/learner*`, `/teacher`, `/classroom/[lessonId]` | `LearnerDashboard`, `LearnerBookings`, `LearnerLessonDetail`, `TeacherSchedule`, `LiveKitClassroom` | Load upcoming/past lessons |
| `POST` | `/api/v1/bookings` | `mvp.createBooking()` | `/learner/bookings` | `LearnerBookings` (`learner-bookings.tsx`) | Confirm booking slot button |
| `POST` | `/api/v1/bookings/{bookingId}/cancel` | `mvp.cancelBooking()` | `/learner/lessons/[lessonId]` | `LearnerLessonDetail` (`learner-lesson-detail.tsx`) | Cancel booking button |
| `POST` | `/api/v1/bookings/{bookingId}/reschedule` | `mvp.rescheduleBooking()` | `/learner/lessons/[lessonId]` | `LearnerLessonDetail` (`learner-lesson-detail.tsx`) | Reschedule slot confirm button |
| `GET` | `/api/v1/learners/{learnerId}/progress` | `mvp.getLearnerProgress()` | `/classroom/[lessonId]` | `ClassroomSidebar` (`classroom-sidebar.tsx`) | Teacher views student progress tab |
| `GET` | `/api/v1/lessons/{lessonId}/attendance` | `mvp.getLessonAttendance()` | `/learner/lessons/[lessonId]`, `/classroom/[lessonId]` | `LearnerLessonDetail`, `ClassroomSidebar` | Attendance status display |
| `POST` | `/api/v1/lessons/{lessonId}/attendance` | `mvp.recordLessonAttendance()` | `/teacher`, `/classroom/[lessonId]` | `TeacherSchedule`, `ClassroomSidebar` | Teacher records `present`/`late`/`absent`/`excused` |
| `POST` | `/api/v1/lessons/{lessonId}/join` | `mvp.joinLesson()` | `/learner/lessons/[lessonId]`, `/classroom/[lessonId]` | `LearnerLessonDetail`, `LiveKitClassroom` | Join classroom / issue LiveKit token (`roomRecord=false`) |
| `POST` | `/api/v1/lessons/{lessonId}/leave` | `mvp.leaveLesson()` | `/classroom/[lessonId]` | `LiveKitClassroom` (`livekit-classroom.tsx`) | Leave classroom button |
| `GET` | `/api/v1/lessons/{lessonId}/participants` | `mvp.getLessonParticipants()` | `/classroom/[lessonId]` | `LiveKitClassroom`, `ClassroomSidebar` | Participant roster poll/load |
| `GET` | `/api/v1/lessons/{lessonId}/report` | `mvp.getLessonReport()` | `/learner/lessons/[lessonId]`, `/teacher/lessons/[lessonId]/report`, `/classroom/[lessonId]` | `LearnerLessonDetail`, `TeacherLessonReport`, `ClassroomSidebar` | Load published report / teacher draft |
| `POST` | `/api/v1/lessons/{lessonId}/report` | `mvp.saveLessonReport()` | `/teacher/lessons/[lessonId]/report`, `/classroom/[lessonId]` | `TeacherLessonReport`, `ClassroomSidebar` | Save/publish lesson report |
| `PUT` | `/api/v1/lessons/{lessonId}/report-draft` | `mvp.saveLessonReportDraft()` | `/classroom/[lessonId]` | `ClassroomSidebar` (`classroom-sidebar.tsx`) | Save report draft with `expected_revision` |
| `GET` | `/api/v1/me` | `browserSession.profile()` | `/login`, `/classroom/[lessonId]` | `BrowserLoginForm`, `LiveKitClassroom` | Post-login verification & classroom role discovery |
| `POST` | `/api/v1/me/checkout` | `mvp.createSandboxCheckout()` | `/learner/subscription` | `LearnerSubscription` (`learner-subscription.tsx`) | Sandbox checkout button (OFF until `USYD-812`) |
| `POST` | `/api/v1/me/checkout-quotes` | `mvp.createCheckoutQuote()` | `/learner/subscription` | `LearnerSubscription` (`learner-subscription.tsx`) | Preview server-calculated checkout quote |
| `GET` | `/api/v1/me/notifications` | `mvp.listNotifications()` | `/learner` | `LearnerDashboard` (`learner-dashboard.tsx`) | Notifications list load |
| `POST` | `/api/v1/me/notifications/read` | `mvp.markAllNotificationsRead()` | `/learner` | `LearnerDashboard` (`learner-dashboard.tsx`) | Mark all notifications read button |
| `POST` | `/api/v1/me/notifications/{notificationId}/read` | `mvp.markNotificationRead()` | `/learner` | `LearnerDashboard` (`learner-dashboard.tsx`) | Mark single notification read button |
| `GET` | `/api/v1/me/preferences` | `mvp.getPreferences()` | `/learner*`, `/teacher`, `/classroom/[lessonId]` | `LearnerDashboard`, `LearnerBookings`, `LearnerLessonDetail`, `TeacherSchedule`, `LiveKitClassroom` | Load user timezone/locale on mount |
| `GET` | `/api/v1/me/progress` | `mvp.getMyProgress()` | `/learner`, `/classroom/[lessonId]` | `LearnerDashboard`, `ClassroomSidebar` | Learner attendance & evaluation progress card |
| `GET` | `/api/v1/programs` | `mvp.listPrograms()` | `/`, `/programs` | `LiveCatalogStrip` (`live-catalog-strip.tsx`) | Live program catalog grid load |
| `GET` | `/api/v1/programs/{programId}` | `mvp.getProgram()` | `/programs/[slug]` | `LiveProgramDetailPanel` (`live-program-detail-panel.tsx`) | Program detail page hydration |
| `GET` | `/api/v1/public/markets` | `mvp.listMarkets()` | `/learner/subscription` | `LearnerSubscription` (`learner-subscription.tsx`) | Market selector load |
| `GET` | `/api/v1/public/pricing` | `mvp.listPricing()` | `/`, `/programs`, `/learner`, `/learner/subscription` | `LiveCatalogStrip`, `LearnerDashboard`, `LearnerSubscription` | Catalog & plan pricing display |
| `GET` | `/api/v1/queue/metrics` | `mvp.getQueueMetrics()` | `/admin` | `AdminConsole` (`admin-console.tsx`) | Queue metrics card load/refresh |
| `GET` | `/api/v1/subscriptions` | `mvp.listSubscriptions()` | `/learner`, `/learner/subscription` | `LearnerDashboard`, `LearnerSubscription` | Active subscription & credits card |
| `POST` | `/api/v1/subscriptions/{subscriptionId}/cancel` | `mvp.cancelSubscription()` | `/learner/subscription` | `LearnerSubscription` (`learner-subscription.tsx`) | Cancel subscription button |
| `POST` | `/api/v1/subscriptions/{subscriptionId}/refund-request` | `mvp.requestSubscriptionRefund()` | `/learner/subscription` | `LearnerSubscription` (`learner-subscription.tsx`) | Request refund button |
| `POST` | `/api/v1/subscriptions/{subscriptionId}/renew` | `mvp.renewSubscription()` | `/learner/subscription` | `LearnerSubscription` (`learner-subscription.tsx`) | Renew subscription button |
| `GET` | `/api/v1/teacher/availability` | `mvp.listTeacherAvailability()` | `/teacher` | `TeacherSchedule` (`teacher-schedule.tsx`) | Load teacher open slots |
| `POST` | `/api/v1/teacher/availability` | `mvp.createTeacherAvailability()` | `/teacher` | `TeacherSchedule` (`teacher-schedule.tsx`) | Add availability slot form submit |
| `DELETE` | `/api/v1/teacher/availability/{slotId}` | `mvp.deleteTeacherAvailability()` | `/teacher` | `TeacherSchedule` (`teacher-schedule.tsx`) | Delete unbooked slot button |

---

## 3. High-Priority Web Integration Gaps (Implemented in API `0.18.0`, Not Yet Wired in UI)

### 3A. Wrapped in Web SDK (`mvp-client.ts` / `browser-session.ts` / `read-client.ts`) but UNUSED in UI

| Method | Endpoint | Existing Unused SDK Fn | Target Web Route / Owner | Action Required |
|---|---|---|---|---|
| `POST` | `/api/v1/admin/payments/{paymentId}/refund-decision` | `mvp.refundDecisionPayment()` (UNUSED) | Admin | Wire approve/reject refund decision dialog + audit reason in `/admin` |
| `POST` | `/api/v1/admin/pricing-plans` | `mvp.createAdminPricingPlan()` (UNUSED) | Admin | Wire Create Pricing Plan form + audit reason in `/admin` Plans tab |
| `POST` | `/api/v1/admin/programs` | `mvp.createAdminProgram()` (UNUSED) | Admin | Wire Create Program form + audit reason in `/admin` Programs tab |
| `GET` | `/api/v1/admin/roles` | `mvp.getAdminRoles()` (UNUSED) | Admin | Wire Roles & Permissions matrix tab in `/admin` |
| `PATCH` | `/api/v1/admin/subscriptions/{subscriptionId}` | `mvp.updateAdminSubscription()` (UNUSED) | Admin | Wire status/credits adjustment modal + audit reason in `/admin` |
| `GET` | `/api/v1/admin/summary` | `mvp.getAdminSummary()` (UNUSED) | Admin | Wire KPI overview cards at top of `/admin` |
| `POST` | `/api/v1/admin/teachers` | `mvp.createAdminTeacher()` (UNUSED) | Admin | Wire Create Teacher form + audit reason in `/admin` Teachers tab |
| `PATCH` | `/api/v1/admin/users/{userId}` | `mvp.updateAdminUser()` (UNUSED) | Admin | Wire status/role update modal + audit reason in `/admin` Users tab |
| `POST` | `/api/v1/auth/logout` | `browserSession.logout()` (UNUSED) | Identity | Wire sign-out button in `PortalFrame` header |
| `PATCH` | `/api/v1/me/preferences` | `regionalClient.updatePreferences()` (UNUSED) | Identity | Wire preferences/timezone save form in `/learner` profile settings |
| `GET` | `/api/v1/public/timezones` | `readClient.timezones()` (UNUSED) | Identity | Wire into `/learner` preferences/profile timezone picker |

### 3B. Live in API `0.18.0`, Missing from Web SDK & UI

| Method | Endpoint | Module | Action Required |
|---|---|---|---|
| `GET` | `/api/v1/learning-plans/{learningPlan}` | Learning | Wire learning plan card in `/learner` & `/teacher` |
| `PUT` | `/api/v1/learning-plans/{learningPlan}` | Learning | Wire teacher learning plan edit form |
| `POST` | `/api/v1/learning-plans/{learningPlan}/override` | Learning | Wire academic/admin plan override with audit reason |
| `GET` | `/api/v1/me/payments` | Payments | Wire billing history table in `/learner/subscription` |
| `POST` | `/api/v1/payments/checkout` | Payments | Owner gate `USYD-812` (alias) |
| `GET` | `/api/v1/payments/{paymentId}` | Payments | Wire payment status detail in `/learner/subscription` |
| `GET` | `/api/v1/payments/{paymentId}/receipt` | Payments | Wire receipt modal/print view in `/learner/subscription` |
| `POST` | `/api/v1/storage/signed-url` | Storage | Wire when private audio/recitation attachments launch (`USYD-71`) |
| `GET` | `/api/v1/subscriptions/{subscriptionId}/credit-history` | Payments | Wire credit ledger drawer in `/learner/subscription` |
| `GET` | `/api/v1/teachers` | Teachers | Add `listTeachers()` + public `/teachers` discovery page (`USYD-535`) |
| `PUT` | `/api/v1/teachers/me/availability` | Booking | Optional batch UI or keep as contract alias |
| `GET` | `/api/v1/teachers/{teacherId}/availability` | Booking | Add `listPublicTeacherAvailability()` + teacher profile booking picker |

---

## 4. Justified Non-UI / Internal / Mobile-Only / Alias Exceptions

| Method | Endpoint | Classification | Justification |
|---|---|---|---|
| `GET` | `/api/health` | N/A (infra probe) | Infra health probe only |
| `GET` | `/api/v1/auth/me` | N/A (alias of `/api/v1/me`) | Flutter `ApiClient.getProfile()` alias |
| `POST` | `/api/v1/auth/refresh` | N/A (mobile Bearer) | Native mobile token rotation only |
| `GET` | `/api/v1/health` | N/A (infra probe) | Infra/staging readiness probe |
| `GET` | `/api/v1/storage/download` | N/A (signed download URL) | Direct signed object download |
| `POST` | `/api/v1/webhooks/payments/{provider}` | N/A (server-to-server webhook) | External payment gateway HMAC webhook |

---

## 5. Flutter Read-Only Consumer Parity Notes (`mykholy/usayd-flutter` @ `ffb133b`)

- **Wired in `ApiClient`:** `POST /api/v1/auth/register`, `POST /api/v1/auth/login`, `POST /api/v1/auth/refresh`, `POST /api/v1/auth/logout`, `GET /api/v1/auth/me`.
- **Known Mobile-Side Defects (mobile owner action; `usayd-flutter` is read-only):**
  1. `lib/core/network/models/user_profile.dart:28` casts `json['id'] as int`, whereas OpenAPI `0.18.0` `Profile.id` is `string` (`"1"`).
  2. `lib/core/config/environment.dart:41` hardcodes `https://staging-api.usayd.academy/api/v1` instead of live staging `https://usayd-api-staging.mavvix.com/api/v1`.
- **Backend Parity Shipped (PR #119, merged):** `ProfileResource` now returns `phone`, `country`, `status`, `role`, `is_minor: false`; HTTP `429` Problem Details returns both `retryAfter` and `retry_after`.
