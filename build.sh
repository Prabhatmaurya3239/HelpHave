#!/usr/bin/env bash
set -o errexit

pip install --upgrade pip
pip install -r requirements.txt

python manage.py collectstatic --no-input
python manage.py migrate --noinput

if [ "${SEED_DEMO_DATA:-True}" = "True" ]; then
  python manage.py loaddemo
fi
