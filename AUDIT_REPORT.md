# نظام إدارة الأكاديمية — تقرير التدقيق الفني

## CRITICAL — سيتعطل النظام عند التشغيل

| # | المشكلة | الملف | الإصلاح |
|---|---------|-------|---------|
| 1 | `select_related('coached_groups')` يسبب `FieldError` — علاقة عكسية | `apps/coaches/views.py:15` | تغيير إلى `prefetch_related('coached_groups')` |
| 2 | قالب مفقود: `coaches/create.html` | `apps/coaches/views.py:32,45` | إنشاء القالب |
| 3 | قالب مفقود: `users/create.html` | `apps/users/views.py:32,45` | إنشاء القالب |
| 4 | قالب مفقود: `users/delete.html` | `apps/users/views.py:86` | إنشاء القالب |

---

## HIGH — ثغرات وظيفية

| # | المشكلة | الملف | الإصلاح |
|---|---------|-------|---------|
| 5 | لا يوجد تسجيل للنماذج في واجهة المشرف (Admin) | جميع ملفات `apps/*/admin.py` | تسجيل جميع النماذج في Admin |
| 6 | لا يوجد التحقق من صحة النماذج للمستخدمين والمدربين | `apps/users/views.py`، `apps/coaches/views.py` | استخدام Django Forms |
| 7 | 8 من 13 تطبيقاً لديها ملفات اختبار فارغة | `apps/*/tests.py` | كتابة اختبارات فعلية |
| 8 | تطبيقان (users، coaches) ليس لديهما أي اختبارات | — | إنشاء ملفات الاختبار |
| 9 | مصانع الاختبار (`tests/factories/`) غير مستخدمة | `tests/factories/*.py` | إعادة هيكلة الاختبارات لاستخدام المصانع |
| 10 | ملف `__init__.py` مفقود في `templatetags/` | `apps/players/templatetags/` | إضافة `__init__.py` |

---

## MEDIUM — جودة الكود والتوحيد

| # | المشكلة | الملف | الإصلاح |
|---|---------|-------|---------|
| 11 | لا يوجد عرض لحذف اللاعبين | `apps/players/` | إضافة وظيفة الحذف |
| 12 | استيراد غير مستخدم `Q` | `apps/dashboard/views.py:4` | إزالة الاستيراد |
| 13 | مجلدات خطوط فارغة | `static/fonts/cairo/`، `static/fonts/tajawal/` | تنظيف المجلدات غير المستخدمة |
| 14 | `players/edit.html` هو سطر واحد فقط | `apps/players/templates/players/edit.html` | دمج المحتوى مباشرة |
| 15 | أنماط غير متسقة بين وحدات التحكم | `users`/`coaches` مقابل بقية التطبيقات | توحيد استخدام ModelForms |

---

## LOW — جاهزية الإنتاج

| # | المشكلة | الإصلاح |
|---|---------|---------|
| 16 | 5 تحذيرات أمنية من `check --deploy` | تكوين إعدادات HTTPS للإنتاج |
| 17 | لا يوجد ملف `.env` (فقط `.env.example`) | نسخ إلى `.env` بمفتاح سري حقيقي |
| 18 | مفتاح سري احتياطي ثابت في `settings.py:18` | استخدام مفتاح سري فريد في الإنتاج |

---

## هيكل النظام الحالي

### المسارات المتاحة (جميعها تعمل)

| المسار | الوصف |
|--------|-------|
| `/` | لوحة التحكم الرئيسية |
| `/accounts/login/` | تسجيل الدخول |
| `/players/` | قائمة اللاعبين |
| `/players/add/` | إضافة لاعب |
| `/players/<id>/` | ملف اللاعب |
| `/players/<id>/edit/` | تعديل لاعب |
| `/groups/` | قائمة المجموعات |
| `/groups/add/` | إضافة مجموعة |
| `/groups/<id>/` | تفاصيل المجموعة |
| `/attendance/` | تسجيل الحضور اليومي |
| `/attendance/history/` | سجل الحضور |
| `/training/` | جدول التدريبات |
| `/training/add/` | إضافة تدريب |
| `/matches/` | قائمة المباريات |
| `/matches/add/` | إضافة مباراة |
| `/matches/<id>/` | تفاصيل المباراة |
| `/finance/` | نظرة عامة على المالية |
| `/finance/payment/add/` | تسجيل دفعة |
| `/finance/expense/add/` | تسجيل مصروف |
| `/shop/` | المتجر |
| `/shop/add/` | إضافة منتج |
| `/shop/sell/` | تسجيل بيع |
| `/reports/` | التقارير والتحليلات |
| `/settings/` | الإعدادات |
| `/settings/backup/` | إنشاء نسخة احتياطية |
| `/settings/backup/download/<filename>/` | تحميل النسخة الاحتياطية |
| `/users/` | إدارة المستخدمين |
| `/users/create/` | إضافة مستخدم |
| `/users/edit/<id>/` | تعديل مستخدم |
| `/users/delete/<id>/` | حذف مستخدم |
| `/coaches/` | إدارة المدربين |
| `/coaches/create/` | إضافة مدرب |
| `/coaches/edit/<id>/` | تعديل مدرب |
| `/coaches/delete/<id>/` | حذف مدرب |
| `/admin/` | واجهة المشرف (Django Admin) |
| `/api/players/` | REST API للاعبين |
| `/api/dashboard/stats/` | REST API لإحصائيات لوحة التحكم |

### معلومات تسجيل الدخول

| المستخدم | كلمة المرور | الصلاحية |
|----------|-------------|----------|
| `admin` | `admin123` | مدير النظام (superuser) |
| `admin1` | `admin123` | مدير النظام (superuser) |
| `coach1` - `coach4` | `admin123` | مدرب |
| `accountant` | `admin123` | محاسب |
