# أكاديمية أُسَيْد — النسخة التخطيطية النهائية (المصدر READY فقط)

## ماذا تحتوي هذه الحزمة؟
- `source_original/usayd-academy-codex-package/`: ملفات المصدر READY حرفيًا (كل الملفات غير الخطوط، متحقق منها SHA256). لا تعديل على UI/UX أو OpenAPI المصدر.
- `planning/tasks/`: 707 ملف Markdown مستقل، فيها المواصفات والمراجع ومعايير التحقق والمراجعة.
- `planning/sprints/`: 91 sprint مرشحة قابلة لإعادة الجدولة وفق سرعة الفريق. **ليست التزامًا زمنيًا ولا Sprints موجودة بالفعل في Jira**.
- `jira/`: 33 Epic + 707 work items، CSV وPython idempotent import/sync scripts، Dependencies.
- `management/`: Architecture، Code Review، Release Gates، قرارات مالك المشروع.
- `repo_bootstrap/`: ملفات GitHub Actions وPR template وAgent guidance لكل مستودع مستقل، لا تتضمن مشروع Laravel/Next.js/Flutter منشأ فعليًا.
- `automation/`: AI reviewer وقواعد auto-merge مع إعدادات Secure Runner.
- `coverage/`: FR/Screen/Action/API/Journey traceability وSHA256 لكل المصدر.
- `USAYD_GEMINI_CODEX_AUTONOMOUS_MASTER_PROMPT.md`: البرومبت الرئيسي للتنفيذ.

## أول تشغيل
1. اقرأ `management/DECISIONS_AND_GATES.md` والقرارات المعلقة؛ لا تفعل وظائف مدفوعة أو تخص القاصرين بدون اعتماد.
2. أنشئ أو تحقّق من المستودعات الثلاثة: `usayd-api`, `usayd-web`, `usayd-flutter`. كل واحد repo مستقل.
3. جهّز قواعد حماية main وSecrets وCI وفق `automation/README.md`.
4. مشروع Jira الحالي موجود بالفعل؛ لا تعِد استيراد الحزمة أو تشغيل طوابير تاريخية. للتأسيس الأول فقط في مشروع جديد، نفّذ `python jira/jira_sync.py --plan-only` محليًا بلا Credentials (682 صفًا full-stack، واستبعاد 57 تاسك Flutter وEpic واحد)، ثم `--dry-run` للتحقق بالقراءة. يتطلب الإنشاء `--apply` صراحةً بعد مراجعة الخطة. لا ينشئ هذا المسار أي تاسك أو Epic خاص بـFlutter؛ مسؤول الموبايل يدير نطاقه منفصلًا. استخدم Jira الحي للتحقق والتزامن المعتاد.
5. ابدأ Sprint `planning/sprints/S00.md`، تذكرة واحدة لكل feature branch وPull Request، ثم مراجعة وحماية ودمج موثق.
6. تطبيق Flutter يبدأ UI + fixture-driven tests بالتوازي؛ الربط الفعلي يبدأ بعد جاهزية API وcontract.

## مهم
- هذه **حزمة تخطيط وتشغيل آلي قابلة للتهيئة**، ليست Backend ولا Frontend ولا تطبيقًا يعمل في Production.
- لا توجد Secrets أو Token أو اتصال دائم بالـGemini Runner داخل الحزمة. يجب تهيئة وتشغيل runner على حسابك.
- 91 Sprints فقط جدولة مرشحة لكامل النطاق؛ الفريق شخصان، فتوقع إعادة تقدير مستمرة.
- الـAI review لا يصح اعتباره موافقة بشرية. أكمل متطلبات Code Owners / branch rules للحالات الحساسة.
- ملفات الخطوط لا يعاد توزيعها؛ استخدم الأصل المرخص عند التنفيذ.

## الحالة الفعلية والمراجع الحية (26 نوفمبر 2026)
- [حالة GitHub وJira الموثقة](automation/LIVE_DELIVERY_STATE.json) — لا تستخدم التقارير التاريخية كحالة حية.
- [فهرس تصميم كل 169 شاشة](management/SCREEN_DESIGN_CATALOG.md) و[دليل التحويل من التصميم للكود](management/DESIGN_IMPLEMENTATION_GUIDE.md).
- [قرارات المالك المحدثة](management/OWNER_DECISION_REGISTER_2026-11-26.md)، [الخطوة التالية](automation/NEXT_ACTIONS.md).
- المصدر الأصلي immutable. قبل كل تاسك اقرأ الـspec وCanvas وAR/EN HTML والعقود والـFR والصلاحيات. بعد كل PR أو تعديل Jira حدث السجل الحي بأدلة فعلية. Flutter للقراءة فقط في مسار full-stack.

## تحديث 27 نوفمبر 2026
- [دليل التشغيل بين الفرق](architecture/CROSS_TEAM_OPERATIONS_RUNBOOK.md) و[دليل أدلة حماية المستودعات](architecture/REPOSITORY_GOVERNANCE_EVIDENCE.md).
- كل الأدوار التخصصية غير معينة بحسب تأكيد المالك؛ لا يعتبر ذلك اعتمادًا. لا تبدأ USYD-81 قبل إغلاق USYD-54. لا تطلب كلمات مرور أو مفاتيح API في المحادثة.




## Current verified update — 2026-12-01
USYD-54 Done by owner attestation; USYD-81 Done after Web PR #1 merged at bb755346805371ec9ac46ce37175cf642b6cda24. Exact-head Web CI 46625324517, local deterministic review 46625324533, Automated Quality Gate V2 46625324591 all green. Owner authorized automated engineering review and protected merge without routine human approval. Earlier dated status notes are historical. See [live state](automation/LIVE_DELIVERY_STATE.json) for current progress.


## تحديث 4 ديسمبر 2026
تم دمج API PR #41 وWeb PRs #2/#3. راجع [الحالة الموثقة](automation/LIVE_DELIVERY_STATE.json) لنطاق S00–S03، وعدد التاسكات والحواجز المتبقية. Flutter للقراءة فقط. لا تعتبر الإضافات الجزئية إغلاقاً للتاسك.


## API handoff — 2026-12-04
API #43 Laravel 13.44.1 security patch, #42 mobile Postman/HTTP smoke, #44 two read-only regional routes merged. Current main ff980609af28d7aba84a3016b80d9024731845cf; OpenAPI 0.2.0, 18 operations. User handles deployment; no live base URL claimed. Flutter untouched. USYD-86 In Progress; preference PATCH/quiet hours/theme and account integration next. USYD-80/77 remain In Review. Dependabot #33/#37 requested rebase.


## اعتماد نطاق الشات والاشتراك — 5 ديسمبر 2026
- [المواصفات المعتمدة للنطاق](management/EDUCATIONAL_CHAT_SUBSCRIPTION_2026-12-05.md)
- [عقد الشات المقترح المشترك](architecture/CHAT_CONTRACT.md)
- [ربط تذاكر Jira الحالية](planning/EDUCATIONAL_CHAT_SUBSCRIPTION_TRACEABILITY.md)
- الإطلاق الفعلي مشروط بالموافقات والاختبارات؛ المصدر الأصلي لم يتغير.


## Verified 2026-12-05 update
API #33 and #45 merged; main d95ea1cbf38ccb857ae3cc7829bf8a502388eb6c. OpenAPI 0.3.0: 19 operations; 184 tests / 1804 assertions; actual HTTP GET/PATCH/GET preferences roundtrip passed. Locale/timezone only, no country/payment/booking changes. USYD-86 and USYD-110 remain In Progress. #37 needs fresh rebase. Owner handles staging deployment. Delivery #4 approved educational chat/subscription scope; BOOK/PAY contracts (USYD-92/99), proposed gaps USYD-771, chat USYD-757 and safeguarding USYD-785 not yet implemented. Preserve approved scope and original sources; Flutter read only.


## Verified 2026-12-06 update
Owner approved 21 recommendations in merged Delivery #6; USYD-37/42/48/50/52 Done, USYD-65 In Progress. API #46 merged at 16322fbb6792b1deb04e3fbfcd21dee9cf4d130b with S3 prefix CI and no secret values. Staging URLs supplied, actual readiness not verified. Rotate disclosed credentials; validate isolated IAM/real AWS and legal retention, gather individually approved specialist evidence. See management/OWNER_DECISION_REGISTER_2026-12-06.md. S00 17/32, S01 9/10. Continue business API development without enabling unapproved production features. Flutter read only.


## 2026-12-06 — staging verification checkpoint
Owner confirms setup complete. API PR #47 merged at 38f9048dcd053795c0ed994c9b06899f4f820150; 187 tests / 1832 assertions; read-only `php artisan usayd:verify-staging-storage` available after deployment, with explicit prefix listing checks, mocked CI only. External health URLs could not be accessed by the review tool. No live credentials used. Jira 18 issues labeled with owner decision / specialist or external evidence distinctions; statuses unchanged. USYD-71/64/77/78 updated; no sprint closure asserted. Continue feature development with sensitive production flags off.


## 2026-12-06 — actual staging listing & project-wide status
Operator provided real staging S3 listing PASS (own prefix allowed, production/root denied); 14 migrations Ran, deployed SHA 38f9048d; HTTP readiness previously FAILED, no successful rerun. API #37 merged at 64bb2c919670d253f1d49707e7db6a0535f83209 (187 tests/1832 assertions). Web #4 merged at dd3269d1849d8934097fc4c0bf9a58b817a550e1 (14 Playwright tests, lint/typecheck/build/unit green), USYD-113 In Progress. Full candidate sprint snapshot: automation/ALL_SPRINT_STATUS_2026-12-06.md, 775 tasks/64 Done, 68 unmapped; no Flutter mutations or unverified production claims.


## 2026-12-06 — owner decision scope closure
Delivery #10 merged at 0a46d6f08af08466733bd04177e7a39296893a4c; thirteen owner direction records now Done after documented explicit scope split and actual Jira links to five open release gates USYD-809–813. No original acceptance requirement waived. S00 30/32, S01 9/10. USYD-64/65/71 remain open for actual execution evidence. Owner reports server working, prior strict health rerun not supplied. No sprint closure or production activation asserted. See management/S00_DECISION_CLOSURE_AND_RELEASE_GATES_2026-12-06.md.


## 2026-12-06 — storage, content and typed API increments
API #48 merged e65b5b7d2dbb1652dfea2a9ac0c66a1f830d2a57 (188 tests / 1842 assertions); default listing remains read-only, optional synthetic staging object roundtrip needs actual operator execution. Web #5 merged b02e24dcf7fb69780ad30c83031c7e0ba5ad749d; USYD-112 In Progress, typed read boundary and pinned 0.3.0 excerpt. Delivery #12 merged 53f2102a4d99231db289941fddac56b75b8266fe; 40 content slots in 11 screens inventoried and coordinated staging checklist prepared; no actual approvals inferred. S00 30/32, S01 9/10, S02 7/10, S03 4/10. No new Done; no sprint closure. Owner deploys; Flutter untouched.
