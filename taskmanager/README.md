# Task Management System

Django task and board management application. The repository-level README contains setup instructions and project details.

## Quick start

From this folder, create a virtual environment, install requirements, apply migrations, create your own administrator account and start Django:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

On Windows PowerShell, activate with `.venv\\Scripts\\Activate.ps1`. For Git Bash, `bash setup_and_run.sh` performs the same setup and prompts for an administrator account.

Open http://127.0.0.1:8000/. No built-in demo accounts or default passwords are required.
