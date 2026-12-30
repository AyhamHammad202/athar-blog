#!/usr/bin/env bash
# Render build step.
set -eu
pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate --noinput
# Creates "admin" on the first deploy only; later password changes are kept.
python manage.py shell -c '
import os
from django.contrib.auth import get_user_model
User = get_user_model()
password = os.getenv("DJANGO_SUPERUSER_PASSWORD")
if password and not User.objects.filter(is_superuser=True).exists():
    User.objects.create_superuser("admin", password=password)
'
