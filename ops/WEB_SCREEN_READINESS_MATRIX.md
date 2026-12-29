# Usayd Academy — Web Screen Readiness Matrix

**Jira read:** 2026-12-29T17:20Z (61 distinct keys: USYD-528–585 plus USYD-514/515/516).  
**Source pin:** `usayd-web` main @ `c69e12e4257ed67584c87b8f0e84909ee5301bcf`.

Source route existence, component integration, test outcomes, Jira state and authenticated staging acceptance are distinct. The route tree contains 13 pages (including /admin); this audit does not certify specific browser flows or currently served SHA. The public login form remains gated by staging environment and host; otherwise the closed notice is rendered. Duplicate Done tickets do not prove implementation of their canonical ticket.

| Jira key | Canonical screen | Actual Jira status | Source evidence / gap |
|---|---|---|---|
| [USYD-514](https://mykholy.atlassian.net/browse/USYD-514) | UX-PUBLIC-001: Marketing Home | In Progress | `src/app/page.tsx` exists. |
| [USYD-515](https://mykholy.atlassian.net/browse/USYD-515) | UX-PUBLIC-002: Programs Directory | In Progress | `src/app/programs/page.tsx` exists. |
| [USYD-516](https://mykholy.atlassian.net/browse/USYD-516) | UX-PUBLIC-003: Program Detail | In Progress | `src/app/programs/[slug]/page.tsx` exists. |
| [USYD-528](https://mykholy.atlassian.net/browse/USYD-528) | UX-AUTH-003: Login | In Progress | `src/app/login/page.tsx` exists; gated QA form, otherwise closed notice. |
| [USYD-529](https://mykholy.atlassian.net/browse/USYD-529) | UX-AUTH-004: Password Recovery | To Do | No password recovery page in pinned route tree. |
| [USYD-530](https://mykholy.atlassian.net/browse/USYD-530) | UX-AUTH-005: Welcome Onboarding | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-531](https://mykholy.atlassian.net/browse/USYD-531) | UX-LEARNER-001: Learner Home | To Do | `src/app/learner/page.tsx` exists; dashboard component. |
| [USYD-532](https://mykholy.atlassian.net/browse/USYD-532) | UX-LEARNER-002: My Learning Profile | To Do | No learner profile page in pinned route tree. |
| [USYD-533](https://mykholy.atlassian.net/browse/USYD-533) | UX-LEARNER-003: Programs Discover | To Do | Public `/programs` route exists; dedicated learner discovery screen unverified. |
| [USYD-534](https://mykholy.atlassian.net/browse/USYD-534) | UX-LEARNER-004: Initial Assessment | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-535](https://mykholy.atlassian.net/browse/USYD-535) | UX-LEARNER-005: Teachers Discover | To Do | No public teachers directory page in pinned route tree. |
| [USYD-536](https://mykholy.atlassian.net/browse/USYD-536) | UX-LEARNER-006: Teacher Detail | To Do | No teacher detail page in pinned route tree. |
| [USYD-537](https://mykholy.atlassian.net/browse/USYD-537) | UX-LEARNER-007: Calendar | Done | Related `/learner/bookings`; no separate calendar acceptance demonstrated. |
| [USYD-538](https://mykholy.atlassian.net/browse/USYD-538) | UX-LEARNER-008: Booking Wizard | Done | `/learner/bookings` route exists; source evidence only. |
| [USYD-539](https://mykholy.atlassian.net/browse/USYD-539) | UX-LEARNER-009: Lesson Detail | Done | `/learner/lessons/[lessonId]` route exists. |
| [USYD-540](https://mykholy.atlassian.net/browse/USYD-540) | UX-LEARNER-010: Classroom | To Do | `/classroom/[lessonId]` route exists; real LiveKit PoC not shown. |
| [USYD-541](https://mykholy.atlassian.net/browse/USYD-541) | UX-LEARNER-011: Post-Lesson Report | Done | Related learner lesson detail route; full report acceptance not re-tested. |
| [USYD-542](https://mykholy.atlassian.net/browse/USYD-542) | UX-LEARNER-012: Learning Plan | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-543](https://mykholy.atlassian.net/browse/USYD-543) | UX-LEARNER-013: Daily Study | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-544](https://mykholy.atlassian.net/browse/USYD-544) | UX-LEARNER-014: Revision Queue | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-545](https://mykholy.atlassian.net/browse/USYD-545) | [DUPLICATE — IGNORE; use USYD-540] USYD-T0505 | Done | Duplicate tracking ticket only; refer to canonical key. |
| [USYD-546](https://mykholy.atlassian.net/browse/USYD-546) | [DUPLICATE — IGNORE; use USYD-541] USYD-T0506 | Done | Duplicate tracking ticket only; refer to canonical key. |
| [USYD-547](https://mykholy.atlassian.net/browse/USYD-547) | [DUPLICATE — IGNORE; use USYD-542] USYD-T0507 | Done | Duplicate tracking ticket only; refer to canonical key. |
| [USYD-548](https://mykholy.atlassian.net/browse/USYD-548) | [DUPLICATE — IGNORE; use USYD-543] USYD-T0508 | Done | Duplicate tracking ticket only; refer to canonical key. |
| [USYD-549](https://mykholy.atlassian.net/browse/USYD-549) | [DUPLICATE — IGNORE; use USYD-544] USYD-T0509 | Done | Duplicate tracking ticket only; refer to canonical key. |
| [USYD-550](https://mykholy.atlassian.net/browse/USYD-550) | UX-LEARNER-015: Memory Map | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-551](https://mykholy.atlassian.net/browse/USYD-551) | UX-LEARNER-016: Practice Recording | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-552](https://mykholy.atlassian.net/browse/USYD-552) | UX-LEARNER-017: Exam Catalog | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-553](https://mykholy.atlassian.net/browse/USYD-553) | UX-LEARNER-018: Exam Taking | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-554](https://mykholy.atlassian.net/browse/USYD-554) | UX-LEARNER-019: Exam Results | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-555](https://mykholy.atlassian.net/browse/USYD-555) | UX-LEARNER-020: Competitions Discover | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-556](https://mykholy.atlassian.net/browse/USYD-556) | UX-LEARNER-021: Competition Detail | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-557](https://mykholy.atlassian.net/browse/USYD-557) | UX-LEARNER-022: Competition Preparation | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-558](https://mykholy.atlassian.net/browse/USYD-558) | UX-LEARNER-023: Competition Round | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-559](https://mykholy.atlassian.net/browse/USYD-559) | UX-LEARNER-024: Competition Standings | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-560](https://mykholy.atlassian.net/browse/USYD-560) | UX-LEARNER-025: Competition Result & Appeal | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-561](https://mykholy.atlassian.net/browse/USYD-561) | UX-LEARNER-026: Achievements | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-562](https://mykholy.atlassian.net/browse/USYD-562) | UX-LEARNER-027: AI Study Assistant | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-563](https://mykholy.atlassian.net/browse/USYD-563) | UX-LEARNER-028: Course Library | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-564](https://mykholy.atlassian.net/browse/USYD-564) | UX-LEARNER-029: Subscription & Billing | Done | `/learner/subscription` route exists; live charging gate remains. |
| [USYD-565](https://mykholy.atlassian.net/browse/USYD-565) | UX-LEARNER-030: Notifications | Done | No dedicated notifications page in pinned route tree. |
| [USYD-566](https://mykholy.atlassian.net/browse/USYD-566) | UX-LEARNER-031: Support and Reports | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-567](https://mykholy.atlassian.net/browse/USYD-567) | UX-LEARNER-032: Account Settings | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-568](https://mykholy.atlassian.net/browse/USYD-568) | UX-TEACHER-001: Teacher Login & Onboarding | To Do | Shared login source exists; teacher onboarding acceptance unverified. |
| [USYD-569](https://mykholy.atlassian.net/browse/USYD-569) | UX-TEACHER-002: Teacher Home | To Do | `/teacher` route exists; TeacherSchedule component. |
| [USYD-570](https://mykholy.atlassian.net/browse/USYD-570) | UX-TEACHER-003: Availability | Done | Related `/teacher` schedule route; availability acceptance not re-tested. |
| [USYD-571](https://mykholy.atlassian.net/browse/USYD-571) | UX-TEACHER-004: Teaching Calendar | To Do | Related `/teacher` schedule route; calendar acceptance not re-tested. |
| [USYD-572](https://mykholy.atlassian.net/browse/USYD-572) | UX-TEACHER-005: Lesson Briefing | To Do | No separate briefing route in pinned route tree. |
| [USYD-573](https://mykholy.atlassian.net/browse/USYD-573) | UX-TEACHER-006: Teacher Classroom | To Do | Related `/classroom/[lessonId]` route; real two-adult PoC unverified. |
| [USYD-574](https://mykholy.atlassian.net/browse/USYD-574) | UX-TEACHER-007: Lesson Report Editor | Done | `/teacher/lessons/[lessonId]/report` route exists. |
| [USYD-575](https://mykholy.atlassian.net/browse/USYD-575) | UX-TEACHER-008: My Assigned Learners | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-576](https://mykholy.atlassian.net/browse/USYD-576) | UX-TEACHER-009: Learner Academic Detail | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-577](https://mykholy.atlassian.net/browse/USYD-577) | UX-TEACHER-010: Assessment Workspace | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-578](https://mykholy.atlassian.net/browse/USYD-578) | UX-TEACHER-011: Plan Review Queue | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-579](https://mykholy.atlassian.net/browse/USYD-579) | UX-TEACHER-012: Question Bank Review | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-580](https://mykholy.atlassian.net/browse/USYD-580) | UX-TEACHER-013: Contests Assigned | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-581](https://mykholy.atlassian.net/browse/USYD-581) | UX-TEACHER-014: Contest Judging | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-582](https://mykholy.atlassian.net/browse/USYD-582) | UX-TEACHER-015: Appeals Academic Review | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-583](https://mykholy.atlassian.net/browse/USYD-583) | UX-TEACHER-016: Teacher Pay Statements | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-584](https://mykholy.atlassian.net/browse/USYD-584) | UX-TEACHER-017: Teacher Support | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |
| [USYD-585](https://mykholy.atlassian.net/browse/USYD-585) | UX-TEACHER-018: Teacher Account & Consent | To Do | Dedicated screen acceptance not demonstrated by pinned route tree. |

Additional existing route: `/register` (USYD-526 Unified Signup; live Jira To Do; source only). The Guardian Consent Step (USYD-527 To Do) is not certified. No Jira transitions performed. Full source-to-UI contract trace: [API Web Integration](API_WEB_INTEGRATION_MATRIX.md). A merged or tested route does not authorize live payments, minors, recording, or production cutover.
