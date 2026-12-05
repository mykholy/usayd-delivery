# Live change overlay — Jira traceability (2026-12-05)
Existing tickets verified in Jira; no reimport, no status reset. Owner approved Educational Chat and subscription flow scope. Use this supplement alongside immutable source and historical MASTER_BACKLOG.
| Issue | Role | Scope / dependency |
|---|---|---|
| USYD-756 | Flutter | Parent: inbox/thread and rich chat; 765–768; mock only until 757 |
| USYD-765 | Flutter | Inbox / port / fixtures; review |
| USYD-766 | Flutter | Thread / composer / queue; review |
| USYD-767 | Flutter | Reply/reactions/edit/delete; review |
| USYD-768 | Flutter | Rich types incl video, homework and resource links |
| USYD-757 | API | REST + Socket.IO + assignment/consent/outbox; technical review USYD-92/99; dependencies on booking, consent, storage, safeguards |
| USYD-769 | Web | teacher web chat, learner parity; depends on 757 for live integration |
| USYD-770 | Owner decisions | D2/D15 implementation direction, remaining policy gates stay open |
| USYD-771 | API | G1–G14 subscription contract gaps; preserve PAY/BOOK existing work |
| USYD-772 | Flutter | Subscription parent, 773–784; fixtures can proceed |
| USYD-773–784 | Flutter | plan, assessment, schedule, hold/quote, pay, activation, billing, renewal, lesson changes, refunds, minors, E2E |
| USYD-411/412/366/367 | API | quote, checkout, subscriptions; coordinate 771 |
| USYD-535/538/564/632 | Web | teacher discover, booking, billing, checkout |
| USYD-621/658/440/441/321/722 | Security & QA | safeguarding console/API/escalation and notification E2E |
| USYD-713 | QA | end-to-end subscription |
Implementation order: contract/policy review → API data/policies/REST → transport/outbox/media → mobile/web live integration → security/E2E. Existing mobile mock UI proceeds independently. Do not assign a closed sprint; plan live work against actual sprint capacity. Existing tickets remain in their current status unless evidence supports transition. 
