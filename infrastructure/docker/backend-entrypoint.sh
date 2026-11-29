#!/bin/sh
set -eu

DJANGO_SETTINGS_MODULE=config.settings.user_transition \
    python manage.py prepare_custom_user_transition
python manage.py migrate --noinput
python manage.py collectstatic --noinput --clear

exec "$@"
