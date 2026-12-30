#!/usr/bin/env bash
# Vercel build step. Vercel installs dependencies and runs collectstatic itself.
set -eu
# Preview deployments share the database, so only production may change it.
if [ "${VERCEL_ENV:-}" = "production" ]; then
    python manage.py migrate --noinput
    python manage.py ensure_admin
fi
