# Task Management System

A Django web application for organizing work with boards, tasks, assignments and team profiles.

## Features

- Create boards, assign members and view board progress.
- Create and update tasks with status, priority, assignee and due date.
- Add comments and view personal task lists.
- Register and manage user profiles.
- Django admin interface.

## Technology

Python, Django 4.2, SQLite for local development, Bootstrap 5, and django-crispy-forms.

## Run locally

From the repository root:

```bash
cd taskmanager
python -m venv .venv
```

Activate the virtual environment, then install and initialize the app:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate

python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ and sign in with the superuser you created. No default demo password is included. To use the helper script from Git Bash, run `bash taskmanager/setup_and_run.sh`; it installs dependencies, applies migrations, prompts you to create an administrator, then starts Django.

## Project layout

- `taskmanager/` — Django project settings and entry point.
- `taskmanager/tasks/` — boards, tasks, comments and related views.
- `taskmanager/users/` — registration, profiles and user views.
- `taskmanager/templates/` — page templates.

## Development notes

The checked-in settings are intended for local development. Before deploying publicly, set a unique `DJANGO_SECRET_KEY`, turn `DJANGO_DEBUG` off and set `DJANGO_ALLOWED_HOSTS` to the exact hostnames. The repository currently contains generated Python environment/cache files and a local SQLite database; the root `.gitignore` prevents adding more of those files, but already tracked copies still need a separate cleanup decision.

This repository is an application source project. It does not currently document a live deployment.
