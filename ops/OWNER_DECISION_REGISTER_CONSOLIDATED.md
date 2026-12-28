# Usayd Academy — Consolidated Owner Decision Register & Security Actions

**Updated:** `2026-12-27`  
**Scope:** Pre-launch governance gates required before public production activation (`usaydacademy.com`). Routine engineering decisions are intentionally excluded.  
**Security rule:** **Zero secrets, key IDs, tokens, or personal emails** are stored in this document.

---

## Urgent Mandatory Security Action (Before Relying on Shared Credentials)

> **CRITICAL — Credential Rotation Required**
>
> Staging AWS IAM credentials, production AWS IAM credentials, and LiveKit Cloud API key/secret were previously shared in chat plaintext outside the secret manager. Treat all previously shared credentials as exposed:
>
> 1. **Rotate AWS IAM user `usayd-staging-s3` access key** in AWS IAM; update Forge staging (`shobeklobek`, site `3538206`) secret store only; revoke and delete the old key.
> 2. **Rotate AWS IAM user `usayd-production-s3` access key** in AWS IAM; keep stored strictly for production (never configured on staging); revoke and delete the old key.
> 3. **Rotate LiveKit Cloud API key/secret** for `wss://usayd-academy-z4t3b5dc.livekit.cloud`; update Forge staging secret store only; delete the old key.
> 4. **Verify Forge environment variable name:** `s3_private` in `config/filesystems.php` reads **`AWS_PRIVATE_BUCKET`** (not `AWS_BUCKET`) and **`AWS_PRIVATE_PREFIX`** (`staging/` on staging, `production/` on production).

---

## Decision Matrix (`USYD-809`..`813` + `USYD-65`)

| Gate | Title | Current Documented State | Outstanding Owner Question | Recommended Option | Alternatives | Expected Cost | Key Risks if Deferred | Required Evidence | Approval Authority | Release Impact | Safe for Adult-Only Closed Pilot? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **`USYD-809`** | Legal identity, eligible markets, minors & privacy consent | `To Do`; staging catalog seeded `EG` with `waitlist_only: true` | What is the legal operating entity, exact launch country list, privacy/DPO notice, and minors/guardian consent model? | **Adult-only (18+) Egypt closed pilot first** while legal entity & guardian-consent legal review completes | (a) Launch with minors + guardian OTP; (b) Multi-market GCC launch day 1 | Legal counsel fee (TBD — owner vendor quote) | Regulatory/COPPA/GDPR-equivalent & Egyptian PDPL liability if minors or cross-border data launched unapproved | Signed legal entity notice, approved Privacy Policy AR/EN, eligible markets list, DPO/legal sign-off | Founder / Legal Counsel | **Blocks public launch**; blocks all minors enrollment | **YES** (strictly synthetic/invited 18+ adults in EG only, no minors data) |
| **`USYD-810`** | Quran licence, competition terms, age modes, tagline & badge catalogue | `To Do`; `usayd:seed-pilot-catalog` seeds placeholder track metadata only | Which licensed Quran text/recitation source is approved? What are official competition terms, age modes, tagline, and badge catalogue? | Use **authoritative open-licensed Mushaf text** with verified source attribution; defer competitions & badges until Post-MVP | Commercial licensed audio/text package; custom recorded academy recitations | Licensing fee varies by vendor (TBD) | Copyright/licensing infringement or religious accuracy errors in Quranic text | Written source license, scholarly/academic accuracy sign-off, finalized tagline & age mode policy | Founder / Academic Lead | **Blocks public launch** & `USYD-89`/`USYD-90` finalization | **YES** (internal adult pilot using teacher-guided reading without bundled unlicensed Mushaf assets) |
| **`USYD-811`** | LiveKit vendor, region, DPA & real PoC acceptance | `To Do`; Cloud project provisioned (`wss://usayd-academy-z4t3b5dc.livekit.cloud`), pure-PHP HS256 JWT implemented with `roomRecord: false` | Is LiveKit Cloud approved under signed DPA & EU/MENA data residency? Does a real 2-participant session meet latency/audio/video acceptance? | **Rotate credentials**, confirm LiveKit Cloud EU/nearest region + sign DPA, run **2-adult synthetic PoC** with recording **OFF** | Self-hosted LiveKit in EU VPC (higher ops burden); alternative WebRTC vendor | LiveKit Cloud free/usage tier (TBD — verify billing caps before scaling) | Unapproved cross-border audio/video processing; unverified real-world NAT/reconnection failures | Rotated secret confirmation, signed DPA & region note, 2-participant PoC evidence log (join/audio/video/reconnect/leave) | Founder / Security & Privacy Lead | **Blocks live classroom activation** (`USYD-93`, `USYD-361`) | **CONDITIONAL** (only after credential rotation + DPA check + adult synthetic PoC; recording stays **OFF**) |
| **`USYD-812`** | Commercial price books, merchant profile, payment provider & refunds | `To Do`; pilot seed has EGP plans (`950.00 EGP` / 8 lessons etc.) with `checkout_enabled: false` and sandbox checkout default OFF | Which payment gateway/merchant account is approved (Paymob/Stripe/etc.)? Are pilot EGP prices, tax/FX, renewal, cancellation & refund SLAs final? | **Keep live charging OFF** for pilot; approve one local Egypt gateway in **sandbox mode first** (`PAYMENTS_SANDBOX_ENABLED=true` on staging only) | Direct invoice/bank transfer for closed pilot; Stripe international first | Gateway transaction fees (% per tx, TBD) | Unauthorized charges, tax/VAT mismatch, refund disputes, teacher payout shortfalls | Merchant approval, final signed price book AR/EN, tax/FX note, refund/cancellation/payroll terms | Founder / Finance / Commercial Lead | **Blocks paid checkout** (`USYD-99`, `USYD-367`) | **YES** (using zero-charge/sandbox flows only; live charging **OFF**) |
| **`USYD-813`** | Support staffing & break-glass safeguarding policy | `To Do`; audit log (`audit_events`) immutable triggers verified locally | Who staffs live-lesson support, what are escalation SLAs, and who holds break-glass safeguarding authority? | **Named founder + backup moderator rota** covering scheduled pilot hours only, with documented escalation contact & incident runbook | 24/7 outsourced support desk (premature for pilot) | Internal staff time (no new vendor for closed pilot) | Unhandled live-session incident, teacher/learner dispute, or delayed safeguarding response | Written support rota, SLA targets, escalation contacts, break-glass policy & drill sign-off | Founder / Operations Lead | **Blocks public launch**; blocks minors permanently | **CONDITIONAL** (only for scheduled adult pilot windows with named live contact) |
| **`USYD-65`** | Authentic content & media slots (`40` slots across `11` public screens) | `In Progress`; editorial copy & placeholder track cards deployed; zero invented teacher bios/testimonials | Please supply approved teacher profiles/qualifications, brand photography/illustrations, authentic testimonials (if any), and finalized copy | **Publish only truthful verified content**; omit testimonials until real cohort finishes; use bespoke geometric brand art where photos are pending | Stock photography (less authentic); commission full illustration set | Asset production / photography cost (TBD) | Misleading claims, fake credentials, or copyright issues on public marketing site | Content completion matrix signed off for all 11 public screens (AR/EN alt text included) | Founder / Marketing & Academic Lead | **Blocks public marketing launch** (`USYD-514..516`) | **YES** (staging/closed pilot uses explicit `noindex` preview and synthetic QA profiles) |

---

## Content Completion Matrix (`USYD-65` — Key Public Areas)

| Screen / Route | Existing State | Required Owner Input | Synthetic/Placeholder Allowed in Closed Pilot? |
|---|---|---|---|
| `/` (Marketing Home) | Editorial parchment/night layout deployed; `noindex` on staging | Final approved tagline (`USYD-810`), hero visual, trust metrics (only if verified) | Yes (staging `noindex`) |
| `/programs` & `/programs/[slug]` | 3 editorial tracks + live catalog API strip (reads seeded `EG` API) | Final academic curriculum descriptions, target level criteria, approved pricing copy (`USYD-812`) | Yes (labeled pilot) |
| Teacher profiles (API/Portal) | Admin CRUD implemented; synthetic QA profiles only | Real verified teacher bios, ijaza/qualifications, approved photos, availability windows | Synthetic adult QA only |
| Pricing & checkout copy | Pilot EGP plans seeded; live charging OFF | Approved final prices, VAT/tax notice, refund/cancellation terms (`USYD-812`) | Sandbox only |
| Legal pages (Privacy/Terms/Safeguarding) | Pending `USYD-809` & `USYD-813` | Approved AR/EN Privacy Policy, Terms of Service, Safeguarding Policy, Contact email | Blocked for public launch |

---

## Summary Verdict on Independence of Adult-Only Closed Pilot
- **Can proceed independently (after infra/rotation checks):** `USYD-809` (adults 18+ EG only), `USYD-810` (teacher-guided, no bundled unlicensed Mushaf), `USYD-812` (no live charging / sandbox only), `USYD-65` (staging `noindex`).
- **Must complete minimum pilot condition first:** Rotate exposed AWS + LiveKit keys, verify `USYD-811` DPA/region + 2-adult synthetic PoC (`roomRecord: false`), confirm named support rota (`USYD-813`), and complete staging Forge cron/queue/cookie/S3 roundtrip checks.
- **Public Production (`usaydacademy.com`):** **NO-GO** until **all six** gates above plus `USYD-93` (VIDEO contract) have explicit written sign-off.

---

## ملخص قرارات المالك المطلوبة (بالعربية — `USYD-809..813`, `USYD-65`, `USYD-93`)

> **تنبيه أمني عاجل:** يجب **تدوير جميع المفاتيح التي سبق مشاركتها في المحادثة** (AWS IAM للـ staging/production ومفاتيح LiveKit) وحفظ البدائل داخل Forge Secret Store فقط قبل الاعتماد عليها.

| التذكرة | القرار المطلوب | الخيار الموصى به | البدائل | الدليل المطلوب | صاحب الاعتماد | المخاطر | التكلفة المقدرة | أثره على الإطلاق | هل يمكن بدء Pilot للبالغين بدونه؟ |
|---|---|---|---|---|---|---|---|---|---|
| `USYD-809` | الكيان القانوني، الأسواق المؤهلة، سياسة القُصّر والخصوصية | **تجربة مغلقة للبالغين (18+) في مصر أولاً** | إطلاق فوري للقُصّر أو أسواق الخليج | إشعار قانوني + سياسة خصوصية AR/EN + قائمة أسواق | المؤسس / المستشار القانوني | مخاطر قانونية وحماية بيانات | استشارة قانونية (غير محددة) | **يمنع الإطلاق العام والقُصّر** | **نعم** (بالغون مدعوون في مصر فقط) |
| `USYD-810` | ترخيص نص القرآن، المسابقات، الأنماط العمرية، الشعار والشارات | استخدام **نص مصحف مرخّص ومفتوح** مع تأجيل المسابقات/الشارات | باقة تجارية مرخصة / تسجيلات خاصة | ترخيص مكتوب + مراجعة علمية | المؤسس / المسؤول الأكاديمي | حقوق ملكية أو أخطاء نصية | حسب المورّد | **يمنع الإطلاق العام** و`USYD-89/90` | **نعم** (تلاوة بإشراف معلم بدون أصول غير مرخصة) |
| `USYD-811` | اعتماد LiveKit والمنطقة واتفاقية DPA وتجربة حية | **تدوير المفاتيح** + DPA + تجربة بالغَين (`roomRecord: false`) | استضافة ذاتية أو مزوّد بديل | تأكيد التدوير + DPA + تقرير PoC | المؤسس / الخصوصية والأمن | معالجة صوت/فيديو غير معتمدة | حسب باقة LiveKit | **يمنع تفعيل الفصول الحية** و`USYD-361` | **مشروط** (بعد التدوير والـ DPA والتجربة) |
| `USYD-812` | الأسعار التجارية، بوابة الدفع، الضرائب والاسترداد | **إبقاء الدفع الحقيقي متوقفاً** واعتماد بوابة مصرية بوضع Sandbox | فواتير/تحويل بنكي للتجربة المغلقة | موافقة تاجر + جدول أسعار وضريبة واسترداد | المؤسس / المالية | تحصيلات أو ضرائب أو نزاعات غير صحيحة | عمولة البوابة (غير محددة) | **يمنع الدفع الحقيقي** و`USYD-99/367` | **نعم** (بدون تحصيل فعلي) |
| `USYD-813` | طاقم الدعم وسياسة التصعيد وحماية المستخدمين | **جدول مناوبة للمؤسس + مشرف بديل** أثناء ساعات الحصص | دعم 24/7 خارجي | جدول دعم + SLA + أرقام تصعيد | المؤسس / التشغيل | تأخر التعامل مع الحوادث | وقت الفريق الداخلي | **يمنع الإطلاق العام والقُصّر** | **مشروط** (مناوبة محددة لساعات التجربة) |
| `USYD-65` | المحتوى الأصلي والصور والنبذ الحقيقية (40 موضعاً) | نشر **محتوى حقيقي فقط** وتأجيل التقييمات حتى انتهاء أول دفعة | صور جاهزة مرخصة | مصفوفة محتوى معتمدة AR/EN | المؤسس / التسويق | وعود أو مؤهلات غير موثقة | تكلفة إنتاج (غير محددة) | **يمنع الإطلاق التسويقي** (`514..516`) | **نعم** (الـ Staging محمي بـ `noindex`) |
| `USYD-93` | اعتماد عقد `VIDEO` وآلة الحالات وحدود الخصوصية | اعتماد عقد LiveKit الحالي مع **`roomRecord: false`** وصلاحيات صارمة | تعديل العقد لاحقاً لميزات متقدمة | موافقة تقنية/خصوصية على العقد | المؤسس / المعماري التقني | صلاحيات غرف غير منضبطة | بدون تكلفة إضافية | **يمنع إغلاق `USYD-361`** | **مشروط** (مرتبط بـ `USYD-811`) |
| `USYD-71` | سياسة الـ bucket، منع الوصول العابر للـ prefix وتدوير مفاتيح AWS | **تدوير مفاتيح AWS** + تأكيد حجب الوصول العام وسياسة الاحتفاظ (~30 دقيقة) | نقل إلى حساب/bucket منفصل للـ staging | لقطات IAM/Bucket Policy + تأكيد التدوير | مسؤول AWS / الخصوصية | تسريب أو حذف غير مقصود | ضمن تكلفة S3 الحالية | **يمنع الإطلاق العام** | **لا** (مطلوب قبل تخزين بيانات مستخدمين) |
| `USYD-77` | تأكيد الـ cron الدائم + مهمة طابور اصطناعية + نسخ احتياطي/استعادة | تشغيل فحص Forge `schedule:run` والنسخ المعزول (~30–60 دقيقة) | جدولة خارجية | سجل cron + اختبار طابور + مطابقة جداول الاستعادة | مشغّل Forge | تعطل التذكيرات أو فقدان بيانات | بدون تكلفة إضافية | **يمنع الإطلاق العام** | **مشروط** (قبل أول مستخدمين حقيقيين) |
| `USYD-78` | اعتماد التوثيق التشغيلي وADRs وأسماء المعتمدين | تعيين أسماء المعتمدين وتوقيع المراجعة (~15 دقيقة) | توسيع لجنة المراجعة | تأكيد خطي في Jira | المؤسس / القائد التقني | غياب مرجعية تشغيلية واضحة | بدون تكلفة | **يمنع إغلاق `USYD-78`** | **نعم** (لا يؤثر على الكود) |
| `USYD-361` | قبول `POST /api/v1/lessons/{lessonId}/join` وتجربة فيديو حية | بعد تدوير مفاتيح LiveKit و`DPA`، تنفيذ جلسة بالغَين (~30 دقيقة) | إبقاء الفصول على رابط خارجي مؤقتاً | تقرير PoC (انضمام/صوت/فيديو/إعادة اتصال/مغادرة) | المؤسس / QA | فشل اتصال WebRTC في الشبكات الحقيقية | ضمن باقة LiveKit | **يمنع تفعيل الفصول الحية** | **مشروط** (مرتبط بـ `USYD-811` و`USYD-93`) |

