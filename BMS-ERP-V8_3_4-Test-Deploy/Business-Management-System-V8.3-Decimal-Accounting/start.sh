#!/bin/sh
# Universal start script: optional first-run admin bootstrap, then the web server.
set -e
# Load a local .env when present; hosting dashboards can provide the same variables.
if [ -f .env ]; then set -a; . ./.env; set +a; fi
# TEST DEFAULTS: used only when the host does not provide these variables.
# Change them (or set your own variables) before storing real data.
if [ -z "$ADMIN_EMAIL" ]; then export ADMIN_EMAIL="nebamom609@gmail.com"; fi
if [ -z "$ADMIN_PASSWORD" ] && [ -z "$ADMIN_PASSWORD_HASH" ]; then export ADMIN_PASSWORD='ABCDEFfdase@20076A'; fi
# No PostgreSQL configured: SQLite is used, so one worker.
case "$DATABASE_URL" in postgres*) ;; *) WEB_CONCURRENCY="${WEB_CONCURRENCY:-1}" ;; esac
# No SECRET_KEY configured: generate one once and keep it next to the database.
if [ -z "$SECRET_KEY" ]; then
  KEY_FILE="$(dirname "${SQLITE_PATH:-./business.db}")/.secret_key"
  [ -s "$KEY_FILE" ] || python -c "import secrets;print(secrets.token_hex(32),end='')" > "$KEY_FILE"
  SECRET_KEY="$(cat "$KEY_FILE")"; export SECRET_KEY
fi
python create_super_admin.py
exec gunicorn app:app --bind "0.0.0.0:${PORT:-8000}" \
  --workers "${WEB_CONCURRENCY:-2}" --threads 4 --timeout 60 \
  --access-logfile - --error-logfile -
