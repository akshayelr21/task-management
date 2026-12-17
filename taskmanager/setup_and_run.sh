#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

echo "Installing project dependencies..."
python -m pip install -r requirements.txt

echo "Applying database migrations..."
python manage.py migrate

echo "Create your own administrator account:"
python manage.py createsuperuser

echo "Starting the development server at http://127.0.0.1:8000/"
python manage.py runserver
