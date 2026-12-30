#!/usr/bin/env bash
# Run on PythonAnywhere from the project folder, after creating a "Manual configuration" web app.
# Safe to run again after uploading an update: .env and db.sqlite3 are kept.
set -euo pipefail
cd "$(dirname "$0")"
PROJECT="$PWD"
DOMAIN="$(echo "$USER" | tr '[:upper:]' '[:lower:]').${PYTHONANYWHERE_DOMAIN:-pythonanywhere.com}"
WSGI="${WSGI_FILE:-/var/www/$(echo "$DOMAIN" | tr '.-' '__')_wsgi.py}"
PYTHON="${PYTHON:-python3.12}"

if [ ! -f "$WSGI" ]; then
    echo "Missing $WSGI. Create the web app first (Web tab, Manual configuration, Python 3.12)."
    exit 1
fi

[ -d .venv ] || "$PYTHON" -m venv .venv
.venv/bin/pip install --no-cache-dir -q -r requirements.txt

if [ ! -f .env ]; then
    key="$("$PYTHON" -c 'import secrets; print(secrets.token_hex(40))')"
    (umask 077; printf 'SECRET_KEY=%s\nDEBUG=0\nDB_ENGINE=sqlite\nALLOWED_HOSTS=%s\n' "$key" "$DOMAIN" > .env)
fi

.venv/bin/python manage.py migrate --noinput
.venv/bin/python manage.py collectstatic --noinput

has_admin="$(.venv/bin/python manage.py shell -c 'from django.contrib.auth.models import User; print("admin:", User.objects.filter(is_superuser=True).exists())')"
if [[ "$has_admin" != *"admin: True"* ]]; then
    password=""
    while [ "${#password}" -lt 10 ]; do
        read -rsp "Choose a password for 'admin' (10+ characters): " password
        echo
    done
    DJANGO_SUPERUSER_PASSWORD="$password" .venv/bin/python manage.py ensure_admin
fi

cat > "$WSGI" <<PY
import sys

sys.path.insert(0, "$PROJECT")

import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()
PY

echo
echo "Done. In the Web tab set Virtualenv to $PROJECT/.venv, turn on Force HTTPS, and press Reload."
echo "Site: https://$DOMAIN/"
