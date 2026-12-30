# أثر

مدونة شخصية باللغة العربية، مبنية باستخدام Python 3.12 وDjango 5.2 وPostgreSQL 16. تعمل الخطوط وملفات Bootstrap RTL والرسومات محلياً.

## تثبيت نسخة جديدة

استخدم PostgreSQL 16 مع آخر التحديثات الأمنية. من حساب مسؤول PostgreSQL، أنشئ حساباً وقاعدة بيانات للتطوير. صلاحية إنشاء قواعد البيانات مطلوبة للاختبارات فقط.

```bash
createuser --login --createdb --pwprompt diary
createdb --owner=diary diary
```

من مجلد المشروع، جهّز البيئة وملف الإعدادات.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
chmod 600 .env
python -c 'import secrets; print(secrets.token_hex(40))'
```

ضع القيمة الناتجة في SECRET_KEY وكلمة مرور قاعدة البيانات في PGPASSWORD داخل ملف .env، وعدّل المضيف والمنفذ حسب الحاجة. ثم نفّذ الأوامر التالية. أمر sample_posts اختياري ويضيف أربع مقالات إلى مدونة فارغة.

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py sample_posts
python manage.py test
python manage.py runserver 127.0.0.1:8491
```

## النشر

من لوحة الإدارة اختر «المقالات» ثم «إضافة مقال». أدخل العنوان والنص واختر رسماً. احفظ المقال كمسودة أو اختر «منشور». تظهر أحدث مقالة منشورة في مقدمة الصفحة، ويعرض الأرشيف عشر مقالات في الصفحة. يُستخدم أول سطر من النص كملخص. يبقى الرابط ثابتاً عند تعديل العنوان. إعادة المقال إلى مسودة تخفيه، ونشره مجدداً يحدّث تاريخ النشر.

## النشر التلقائي على سيرفر

كل دفع إلى `main` يشغّل الاختبارات، ثم ينشر على سيرفرك عبر SSH باستخدام Docker Compose (Django وPostgreSQL وCaddy مع HTTPS تلقائي). تُتخطى خطوة النشر ما دام `DEPLOY_HOST` غير مضبوط.

### تجهيز السيرفر (مرة واحدة)

1. سيرفر Ubuntu مع Docker وإضافة Compose وrsync، والمنفذان 80 و443 مفتوحان.
2. مستخدم للنشر ضمن مجموعة `docker` (هذه المجموعة تمنح صلاحيات تعادل root).
3. نطاق يشير إلى عنوان السيرفر. إن لم يكن لديك نطاق فاستخدم `<IP>.sslip.io`.
4. مفتاح SSH خاص بالنشر: `ssh-keygen -t ed25519 -f deploy_key -N ""`، وأضف `deploy_key.pub` إلى `~/.ssh/authorized_keys` في السيرفر.

### إعدادات GitHub

من Settings ثم Secrets and variables ثم Actions.

| النوع | الاسم | القيمة |
|---|---|---|
| Variable | `DEPLOY_HOST` | عنوان السيرفر |
| Variable | `DEPLOY_USER` | مستخدم النشر |
| Variable | `DOMAIN` | النطاق، دون https |
| Secret | `SSH_PRIVATE_KEY` | محتوى `deploy_key` |
| Secret | `SSH_KNOWN_HOSTS` | ناتج `ssh-keyscan <IP>` بعد مطابقة البصمة |

ثم من تبويب Actions اختر `Test and deploy` واضغط Run workflow.

### بعد أول نشر

```bash
cd ~/athar
docker compose exec web python manage.py createsuperuser
```

تُولَّد الأسرار في `~/athar/.env` على السيرفر عند أول نشر ولا تُكتب فوقها لاحقاً. خذ نسخة احتياطية دورية:

```bash
docker compose exec -T db pg_dump -U diary diary > backup.sql
```

## استضافة مجانية: Render مع Neon

1. في https://neon.tech أنشئ مشروعاً في منطقة Frankfurt، ومن Connect خذ: المضيف، اسم القاعدة، المستخدم، وكلمة المرور.
2. في https://render.com سجّل بحساب GitHub، ثم New ثم Blueprint، واختر هذا المستودع.
3. أدخل القيم المطلوبة: `PGHOST` و`PGDATABASE` و`PGUSER` و`PGPASSWORD` من Neon، و`DJANGO_SUPERUSER_PASSWORD` كلمة مرور قوية لحساب `admin`.
4. بعد البناء يعمل الموقع على العنوان الظاهر في Render، ولوحة الإدارة على `/admin/`.

كل دفع إلى `main` يُنشر تلقائياً بعد نجاح اختبارات GitHub Actions. الخدمة المجانية تنام عند عدم الزيارة، فيتأخر أول طلب بعدها.

## الموارد

- Bootstrap RTL 5.3.3 (MIT)
- Readex Pro (SIL Open Font License، انظر OFL.txt)
