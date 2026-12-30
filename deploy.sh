#!/bin/sh
# Runs on the server, inside the project directory. Usage: sh deploy.sh <domain>
set -eu
umask 077
if [ ! -f .env ]; then
    printf 'SECRET_KEY=%s\nPGPASSWORD=%s\n' "$(openssl rand -hex 40)" "$(openssl rand -hex 24)" > .env
fi
sed -i '/^DOMAIN=/d' .env
printf 'DOMAIN=%s\n' "$1" >> .env
# The Caddyfile is bind-mounted and must be readable by the container.
chmod 644 Caddyfile
docker compose up -d --build --remove-orphans --wait
docker compose restart caddy
