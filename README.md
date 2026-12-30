# أثر

مدونة شخصية باللغة العربية، مبنية باستخدام Django 5.2. قاعدة البيانات SQLite (ملف `db.sqlite3` داخل المشروع، ولا تحتاج تنصيب شيء).

## التشغيل على localhost

### 1. المتطلبات

- [Python](https://www.python.org/downloads/) 3.10 أو أحدث. في ويندوز فعّل خيار **Add python.exe to PATH** أثناء التنصيب.
- تنزيل المشروع: من صفحة المستودع اضغط **Code** ثم **Download ZIP** وفك الضغط، أو استخدم `git clone`.

افتح الطرفية (Terminal أو PowerShell) داخل مجلد المشروع، وهو المجلد الذي يحتوي `manage.py`.

### 2. التجهيز (مرة واحدة)

**ويندوز (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
copy .env.example .env
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py createsuperuser
.venv\Scripts\python manage.py sample_posts
```

**ماك ولينكس**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
.venv/bin/python manage.py migrate
.venv/bin/python manage.py createsuperuser
.venv/bin/python manage.py sample_posts
```

`createsuperuser` يطلب اسم مستخدم وبريداً (يمكن تركه فارغاً) وكلمة مرور لا تظهر أثناء الكتابة. أما `sample_posts` فاختياري ويضيف أربع مقالات تجريبية.

### 3. التشغيل (كل مرة)

ويندوز:

```powershell
.venv\Scripts\python manage.py runserver
```

ماك ولينكس:

```bash
.venv/bin/python manage.py runserver
```

ثم افتح المتصفح:

- الموقع: http://127.0.0.1:8000/
- لوحة الإدارة: http://127.0.0.1:8000/admin/

أبقِ نافذة الطرفية مفتوحة. للإيقاف اضغط `Ctrl+C`.

## الكتابة والنشر

من لوحة الإدارة اختر «المقالات» ثم «إضافة مقال»، واحفظه مسودة أو «منشور».

## ملاحظات

- مقالاتك محفوظة في `db.sqlite3`. خذ منه نسخة احتياطية.
- نسيت كلمة المرور: شغّل `manage.py changepassword <username>` بنفس طريقة الأوامر أعلاه.
- الاختبارات: `manage.py test`.
- هذه الإعدادات للتشغيل المحلي فقط، وليست للنشر على الإنترنت.

## الموارد

- Bootstrap RTL 5.3.3 (MIT)
- Readex Pro (SIL Open Font License، انظر OFL.txt)
