# خطة تنفيذ النظام — جميع التفاصيل والوظائف المفقودة

> تم إعدادها بناءً على تدقيق شامل للنظام. الأولوية: حرج > عالي > متوسط > منخفض.

---

## المرحلة 0: إصلاحات حرجة (3 أخطاء)

| # | المشكلة | الملف | الإجراء |
|---|---------|-------|---------|
| 0.1 | `utils.py` يشير إلى `Settings` بدلاً من `AcademySettings` | `academy_project/utils.py:11` | تغيير `Settings` → `AcademySettings` |
| 0.2 | إحصائيات المباريات في ملف اللاعب ثابتة (12, 5, 3) | `players/profile.html:163-175` | ربطها بـ `MatchPlayerStat` |
| 0.3 | زر تسجيل الخروج يقبل GET — ثغرة CSRF | `accounts/views.py:27-30` | جعل logout يرفض GET |

---

## المرحلة 1: وحدات تحكم CRUD المفقودة (23 وظيفة)

### 1.1 المجموعات (Groups)

| # | الوظيفة | المسار | الملفات المطلوبة |
|---|---------|--------|------------------|
| 1.1.1 | تعديل مجموعة | `/groups/<id>/edit/` | view + url + قالب edit |
| 1.1.2 | حذف مجموعة | `/groups/<id>/delete/` | view + url + قالب delete |
| 1.1.3 | إضافة `unique=True` لاسم المجموعة | `groups/models.py` | ترحيل قاعدة بيانات |

### 1.2 الحضور (Attendance)

| # | الوظيفة | المسار | الملفات المطلوبة |
|---|---------|--------|------------------|
| 1.2.1 | تعديل سجل حضور | `/attendance/<id>/edit/` | view + url + قالب edit |
| 1.2.2 | حذف سجل حضور | `/attendance/<id>/delete/` | view + url + قالب delete |
| 1.2.3 | تقرير حضور لاعب | `/attendance/player/<id>/` | view + url + قالب |
| 1.2.4 | دعم `late` و `excused` في واجهة الحضور | تحديث `daily.html` | إضافة أزرار radio |

### 1.3 التدريبات (Training)

| # | الوظيفة | المسار | الملفات المطلوبة |
|---|---------|--------|------------------|
| 1.3.1 | تعديل تدريب | `/training/<id>/edit/` | view + url + قالب edit |
| 1.3.2 | حذف تدريب | `/training/<id>/delete/` | view + url + قالب delete |
| 1.3.3 | تفاصيل تدريب | `/training/<id>/` | view + url + قالب detail |
| 1.3.4 | عرض تقويم التدريبات | `/training/calendar/` | view + url + تقويم JS |
| 1.3.5 | كشف تعارض المواعيد للمدربين | `training/forms.py` | إضافة `clean()` |
| 1.3.6 | عرض `notes` في `schedule.html` | تحديث القالب | إضافة سطر للملاحظات |

### 1.4 المباريات (Matches)

| # | الوظيفة | المسار | الملفات المطلوبة |
|---|---------|--------|------------------|
| 1.4.1 | تعديل مباراة | `/matches/<id>/edit/` | view + url + قالب edit |
| 1.4.2 | حذف مباراة | `/matches/<id>/delete/` | view + url + قالب delete |
| 1.4.3 | تعديل النتيجة | `/matches/<id>/score/` | view + url (نموذج بسيط) |
| 1.4.4 | إدارة إحصائيات اللاعبين (تعديل/حذف) | `/matches/<id>/stats/<stat_id>/` | view + url |
| 1.4.5 | إدخال جماعي للإحصائيات | تحديث `matches/detail.html` | نموذج متعدد اللاعبين |
| 1.4.6 | حساب `result` تلقائياً | `matches/forms.py` | إخفاء `result` وحسابه في `save()` |

### 1.5 المالية (Finance)

| # | الوظيفة | المسار | الملفات المطلوبة |
|---|---------|--------|------------------|
| 1.5.1 | تعديل دفعة | `/finance/payment/<id>/edit/` | view + url + قالب edit |
| 1.5.2 | حذف دفعة | `/finance/payment/<id>/delete/` | view + url + قالب delete |
| 1.5.3 | تعديل مصروف | `/finance/expense/<id>/edit/` | view + url + قالب edit |
| 1.5.4 | حذف مصروف | `/finance/expense/<id>/delete/` | view + url + قالب delete |
| 1.5.5 | قائمة كاملة بالمدفوعات | `/finance/payments/` | view + url + قالب مع pagination |
| 1.5.6 | قائمة كاملة بالمصروفات | `/finance/expenses/` | view + url + قالب مع pagination |
| 1.5.7 | إيصال طباعة | `/finance/payment/<id>/receipt/` | view + قالب طباعة |
| 1.5.8 | عرض `category` و `notes` في جدول المصروفات | تحديث `overview.html` | إضافة أعمدة |

### 1.6 المتجر (Shop)

| # | الوظيفة | المسار | الملفات المطلوبة |
|---|---------|--------|------------------|
| 1.6.1 | تعديل منتج | `/shop/<id>/edit/` | view + url + قالب edit |
| 1.6.2 | حذف منتج | `/shop/<id>/delete/` | view + url + قالب delete |
| 1.6.3 | سجل المبيعات | `/shop/sales/` | view + url + قالب مع pagination |
| 1.6.4 | تفاصيل منتج | `/shop/<id>/` | view + url + قالب detail |
| 1.6.5 | التحقق من `quantity > 0` عند البيع | `shop/views.py` | إضافة شرط |

---

## المرحلة 2: إصلاح القوالب (19 مشكلة)

| # | المشكلة | الملف | الإجراء |
|---|---------|-------|---------|
| 2.1 | `address` لا يظهر في ملف اللاعب | `players/profile.html` | إضافة عرض العنوان |
| 2.2 | `description` المجموعة لا يظهر | `groups/detail.html` | إضافة عرض الوصف |
| 2.3 | `notes` التدريب لا يظهر | `training/schedule.html` | إضافة عرض مع أيقونة |
| 2.4 | `email` و `avatar` غير موجودين في users/coaches | قوالب create/edit | إضافة حقول رفع صورة وبريد |
| 2.5 | أزرار edit/delete في `matches/list.html` مفقودة | `matches/list.html` | إضافة أزرار الإجراءات |
| 2.6 | أزرار edit/delete في `training/schedule.html` مفقودة | `training/schedule.html` | إضافة أزرار الإجراءات |
| 2.7 | أزرار edit/delete في `finance/overview.html` مفقودة | `finance/overview.html` | إضافة أزرار لكل صف |
| 2.8 | زر حذف لاعب من قائمة اللاعبين | `players/list.html` | إضافة زر حذف في الجدول |
| 2.9 | تصدير قائمة اللاعبين CSV | `players/list.html` | إضافة زر CSV |
| 2.10 | البحث في `players/list.html` لا يعمل | `players/list.html` | ربطه بـ form أو JS |
| 2.11 | فلتر المجموعة في `players/list.html` ثابت | `players/list.html` | جلب ديناميكي من DB |
| 2.12 | البحث في `users/list.html` و `coaches/list.html` لا يعمل | القوالب | ربطها بالـ view |
| 2.13 | أزرار `settings.html` (حذف النسخة) لا تعمل | `settings_app/settings.html` | ربطها أو إزالتها |
| 2.14 | زر edit في `shop/products.html` لا يعمل | `shop/products.html` | ربطه بالمسار الجديد |
| 2.15 | طباعة الفواتير والتقارير | جميع القوالب | إضافة CSS طباعة مناسب |
| 2.16 | أيقونة الجرس في topbar ثابتة | `_topbar.html` | إزالة أو ربط بالإشعارات |
| 2.17 | عرض `last_login` للمستخدمين | `users/list.html` | إضافة عمود |
| 2.18 | تفعيل `is_active` للمستخدمين (تعطيل/تفعيل) | `users/views.py` | إضافة toggle |
| 2.19 | حذف مدرب/مستخدم عبر POST فقط | قوالب delete | التأكد من form method=POST |

---

## المرحلة 3: Pagination (9 قوائم)

إضافة `Paginator` إلى:

| # | الصفحة |
|---|--------|
| 3.1 | قائمة اللاعبين |
| 3.2 | سجل الحضور |
| 3.3 | قائمة المباريات |
| 3.4 | المدفوعات |
| 3.5 | المصروفات |
| 3.6 | المنتجات |
| 3.7 | المبيعات |
| 3.8 | المستخدمون |
| 3.9 | المدربون |

---

## المرحلة 4: REST API (22 نقطة نهاية)

إنشاء `api_views.py` في كل تطبيق مع `ModelViewSet`:

| # | نقطة النهاية | Serializer |
|---|-------------|-----------|
| 4.1 | `GET/POST /api/groups/` | `GroupSerializer` |
| 4.2 | `GET/PUT/DELETE /api/groups/{id}/` | `GroupSerializer` |
| 4.3 | `GET/POST /api/attendance/` | `AttendanceSerializer` |
| 4.4 | `GET /api/attendance/today/?group=X` | `AttendanceSerializer` |
| 4.5 | `GET/POST /api/training/` | `TrainingSerializer` |
| 4.6 | `GET/PUT/DELETE /api/training/{id}/` | `TrainingSerializer` |
| 4.7 | `GET/POST /api/matches/` | `MatchSerializer` |
| 4.8 | `GET/PUT/DELETE /api/matches/{id}/` | `MatchSerializer` |
| 4.9 | `GET/POST /api/matches/{id}/stats/` | `MatchPlayerStatSerializer` |
| 4.10 | `GET/POST /api/finance/payments/` | `PaymentSerializer` |
| 4.11 | `GET/POST /api/finance/expenses/` | `ExpenseSerializer` |
| 4.12 | `GET/POST /api/shop/products/` | `ProductSerializer` |
| 4.13 | `GET/POST /api/shop/sales/` | `SaleSerializer` |
| 4.14 | `GET /api/shop/low-stock/` | `ProductSerializer` |
| 4.15 | `GET /api/reports/financial/` | JSON |
| 4.16 | `GET /api/reports/attendance/` | JSON |
| 4.17 | `GET /api/reports/players/` | JSON |
| 4.18 | `GET /api/users/` | `UserSerializer` |
| 4.19 | `GET /api/coaches/` | `UserSerializer` |
| 4.20 | `GET/PUT /api/settings/` | `AcademySettingsSerializer` |
| 4.21 | `GET /api/search/?q=text` | JSON |
| 4.22 | `POST /api/auth/login/`, `POST /api/auth/logout/` | Token/Session |

---

## المرحلة 5: التحقق من صحة البيانات (14 مشكلة)

| # | المشكلة | الإجراء |
|---|---------|---------|
| 5.1 | إنشاء `UserForm` و `CoachForm` | استخدام ModelForm |
| 5.2 | منع تكرار أسماء المجموعات | `unique=True` |
| 5.3 | منع تكرار أرقام هواتف اللاعبين | `unique=True` |
| 5.4 | التحقق من `join_date > birth_date` | إضافة `clean()` |
| 5.5 | التحقق من مطابقة الفئة العمرية | التحقق من `group.age` |
| 5.6 | التحقق من تاريخ التدريب (ليس في الماضي) | إضافة `clean_date()` |
| 5.7 | الحد الأقصى للنتيجة | `MaxValueValidator` |
| 5.8 | التحقق من `amount > 0` | `MinValueValidator` |
| 5.9 | كشف تعارض مواعيد التدريب للمدرب | التحقق من عدم وجود تدريب آخر |
| 5.10 | التحقق من قوة كلمة المرور | `MinLengthValidator` |

---

## المرحلة 6: نظام الإشعارات والنشاطات

| # | المكون |
|---|--------|
| 6.1 | إنشاء تطبيق `notifications` مع نموذج `Notification` |
| 6.2 | إما `django-simple-history` أو `ActivityLog` مخصص |
| 6.3 | عرض الإشعارات في القائمة الجانبية (`_topbar.html`) |
| 6.4 | صفحة `/notifications/` مع قائمة |
| 6.5 | Context processor لعدد الإشعارات |

---

## المرحلة 7: تصدير البيانات واستيرادها

| # | المكون |
|---|--------|
| 7.1 | CSV للاعبين |
| 7.2 | CSV للحضور |
| 7.3 | CSV للمالية |
| 7.4 | PDF للمباريات (قالب طباعة) |
| 7.5 | إيصال دفع (قالب طباعة) |
| 7.6 | استيراد لاعبين من CSV |

---

## المرحلة 8: الاختبارات

إنشاء اختبارات لكل تطبيق (10 تطبيقات):

| # | التطبيق | الاختبارات المطلوبة |
|---|---------|-------------------|
| 8.1 | accounts | login, logout, permissions |
| 8.2 | players | CRUD كامل, model/form/api tests |
| 8.3 | groups | CRUD, unique name |
| 8.4 | attendance | CRUD, duplicates, filters |
| 8.5 | training | CRUD, conflict detection |
| 8.6 | matches | CRUD, score resolution, stats |
| 8.7 | finance | payments, expenses, permissions |
| 8.8 | shop | products, sales, low stock |
| 8.9 | reports | analytics calculations |
| 8.10 | settings_app | settings CRUD, backup |

---

## المرحلة 9: تحسينات JavaScript والواجهة (8 ميزات)

| # | الميزة |
|---|--------|
| 9.1 | بحث مباشر عبر JS fetch |
| 9.2 | فلاتر ديناميكية |
| 9.3 | تأكيد الحذف عبر modal |
| 9.4 | تحريك القائمة الجانبية (موبايل) |
| 9.5 | فرز الجداول (click header) |
| 9.6 | إظهار/إخفاء كلمة المرور |
| 9.7 | معاينة رفع الصور |
| 9.8 | spinner أثناء الإرسال |

---

## إجمالي التقدير

| المرحلة | المهام | التقدير |
|---------|--------|---------|
| 0 — إصلاحات حرجة | 3 | 30 دقيقة |
| 1 — CRUD المفقودة | 23 وظيفة | 4-6 ساعات |
| 2 — إصلاح القوالب | 19 مشكلة | 3-4 ساعات |
| 3 — Pagination | 9 قوائم | 1-2 ساعات |
| 4 — REST API | 22 نقطة نهاية | 4-6 ساعات |
| 5 — التحقق من البيانات | 10 مشاكل | 1-2 ساعات |
| 6 — الإشعارات | 5 مكونات | 2-3 ساعات |
| 7 — التصدير والاستيراد | 6 مكونات | 2-3 ساعات |
| 8 — الاختبارات | 10 تطبيقات | 4-6 ساعات |
| 9 — تحسينات JS | 8 ميزات | 2-3 ساعات |
| **المجموع** | **~115 مهمة** | **24-36 ساعة** |
