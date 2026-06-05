# Task Management System
### Amal College of Advanced Studies (Autonomous), Nilambur
**Fourth Semester Internship Project (2024 Admn.)**

| Field | Details |
|-------|---------|
| SI No | 14 |
| Register Number | AZAYBOT015 |
| Student Name | AKSHAY P |
| Project Title | Task Management System |

---

## Project Description

A full-featured **Task Management System** built with Django and Python. 
Tracks tasks and project workflow with three core modules:

- **Task Boards** — Kanban-style project boards with visual columns
- **Status Tracking** — Real-time task status: To Do → In Progress → Review → Done
- **Users** — Team member management with roles and profiles

---

## Tech Stack

- **Backend**: Python 3.x, Django 4.2
- **Database**: SQLite3 (development)
- **Frontend**: Bootstrap 5, Bootstrap Icons
- **Forms**: django-crispy-forms

---

## Setup & Installation

### Prerequisites
- Python 3.8 or higher installed
- pip package manager

### Quick Start

```bash
# 1. Navigate to the project folder
cd taskmanager

# 2. Run the setup script (installs everything + creates demo data)
bash setup_and_run.sh
```

### Manual Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Start server
python manage.py runserver
```

---

## Login

Open your browser and go to: **http://127.0.0.1:8000**

**Demo Accounts (after running setup_and_run.sh):**
- Admin: `admin` / `admin123`
- Student: `akshay` / `akshay123`

**Admin Panel:** http://127.0.0.1:8000/admin

---

## Features

### Task Boards Module
- Create multiple project boards with custom colors
- Add team members to boards
- View board progress with progress bar

### Status Tracking Module
- Kanban board view (To Do / In Progress / Review / Done)
- Quick status update buttons
- Priority levels: Low / Medium / High / Critical
- Due date tracking with overdue alerts
- Task comments

### Users Module
- User registration and login
- User profiles with roles (Admin, Manager, Developer, Designer, Tester)
- Team member directory
- Task statistics per user

---

## Project Structure

```
taskmanager/
├── manage.py
├── requirements.txt
├── setup_and_run.sh
├── taskmanager/          # Project settings
│   ├── settings.py
│   └── urls.py
├── tasks/                # Task Boards + Status Tracking
│   ├── models.py         # Board, Task, Comment models
│   ├── views.py          # All task views
│   ├── forms.py
│   └── urls.py
├── users/                # Users Module
│   ├── models.py         # UserProfile model
│   ├── views.py
│   ├── forms.py
│   └── urls.py
└── templates/            # HTML templates
    ├── base.html
    ├── tasks/
    └── users/
```

---

*Developed as part of 4th Semester Internship — Amal College of Advanced Studies*
