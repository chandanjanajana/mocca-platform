#!/usr/bin/env bash
set -o errexit

python manage.py migrate --noinput
python manage.py ensure_admin
exec gunicorn config.wsgi:application
