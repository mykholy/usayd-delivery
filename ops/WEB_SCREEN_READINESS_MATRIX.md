# Usayd Academy — Web Screen Readiness Matrix

**Generated:** `2026-12-29`  
**Scope:** Student, Teacher, and Public screen parity (`USYD-528` through `USYD-585`), verified against actual routes on `usayd-web` main @ `c69e12e`.

---

## 1. Verified Route Readiness Table

| Screen / Feature | Primary Route | Implemented Files in `usayd-web` | Jira Status |
|---|---|---|---|
| Marketing Home & Programs | `/`, `/programs`, `/programs/[slug]` | `src/app/page.tsx`, `src/app/programs/page.tsx`, `src/app/programs/[slug]/page.tsx` | `Done` (Verified via Playwright) |
| Authentication (Login / Register) | `/login`, `/register` | `src/app/login/page.tsx`, `src/app/register/page.tsx` | `Done` (Verified via Playwright) |
| Learner Portal | `/learner`, `/learner/bookings`, `/learner/subscription` | `src/app/learner/page.tsx`, `src/app/learner/bookings/page.tsx`, `src/app/learner/subscription/page.tsx` | `Done` (Verified via Playwright) |
| Classroom & Lessons | `/classroom/[lessonId]`, `/learner/lessons/[id]` | `src/app/classroom/[lessonId]/page.tsx`, `src/app/learner/lessons/[lessonId]/page.tsx` | `Done` (Verified) |
| Public Teacher Discovery | `/teachers`, `/teachers/[teacherId]` | `src/app/teachers/page.tsx`, `src/app/teachers/[teacherId]/page.tsx` | `In Progress` (Active Track 4B) |
| Student Profile & Payments | `/learner/profile`, `/learner/payments` | Pending parallel Track 4A implementation | `In Progress` |
| Teacher Portal & Bulk Schedule | `/teacher`, `/teacher/lessons/[id]` | `src/app/teacher/page.tsx`, `src/app/teacher/lessons/[lessonId]/page.tsx` | `Done` / `In Progress` (Track 5 active) |

---

## 2. Compliance & Governance
- **Strict Factuality:** Only routes physically verified in `usayd-web/src/app` are marked `Done`. Unbuilt or in-progress screens are correctly classified as `In Progress` pending active parallel swarm execution.
