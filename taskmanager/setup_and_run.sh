#!/bin/bash
# ================================================================
# Task Management System - Setup Script
# Student: AKSHAY P | Reg: AZAYBOT015
# Amal College of Advanced Studies, Nilambur
# 4th Semester Internship Project
# ================================================================

echo "======================================="
echo "  Task Management System - Setup"
echo "  Student: AKSHAY P | AZAYBOT015"
echo "======================================="
echo ""

# Install dependencies
echo "[1/4] Installing dependencies..."
pip install Django==4.2.7 Pillow==10.1.0 django-crispy-forms==2.1 crispy-bootstrap5==0.7

echo ""
echo "[2/4] Running database migrations..."
python manage.py makemigrations
python manage.py migrate

echo ""
echo "[3/4] Creating demo data..."
python manage.py shell << 'PYEOF'
from django.contrib.auth.models import User
from tasks.models import Board, Task

# Create superuser
if not User.objects.filter(username='admin').exists():
    admin = User.objects.create_superuser('admin', 'admin@amalcollege.edu', 'admin123')
    admin.first_name = 'Admin'
    admin.save()
    print("Created admin user: admin / admin123")

# Create demo student user
if not User.objects.filter(username='akshay').exists():
    akshay = User.objects.create_user('akshay', 'akshay@amalcollege.edu', 'akshay123')
    akshay.first_name = 'Akshay'
    akshay.last_name = 'P'
    akshay.save()
    print("Created user: akshay / akshay123")

# Create sample board
admin = User.objects.get(username='admin')
akshay = User.objects.get(username='akshay')

if not Board.objects.exists():
    board = Board.objects.create(
        name='Task Management System',
        description='4th Semester Internship Project - Amal College',
        owner=admin,
        color='#4361ee'
    )
    board.members.add(akshay)

    # Sample tasks
    Task.objects.create(title='Design Database Schema', board=board, created_by=admin,
        assigned_to=akshay, status='done', priority='high', description='Design ER diagram and DB schema')
    Task.objects.create(title='Setup Django Project', board=board, created_by=admin,
        assigned_to=akshay, status='done', priority='high')
    Task.objects.create(title='Implement Task Boards', board=board, created_by=admin,
        assigned_to=akshay, status='in_progress', priority='high')
    Task.objects.create(title='Status Tracking Module', board=board, created_by=admin,
        assigned_to=akshay, status='in_progress', priority='medium')
    Task.objects.create(title='User Authentication', board=board, created_by=admin,
        assigned_to=akshay, status='todo', priority='medium')
    Task.objects.create(title='Write Project Report', board=board, created_by=admin,
        assigned_to=akshay, status='todo', priority='low')
    print("Created sample board with tasks!")

print("Demo data created successfully!")
PYEOF

echo ""
echo "[4/4] Starting development server..."
echo ""
echo "======================================="
echo "  App running at: http://127.0.0.1:8000"
echo ""
echo "  Login credentials:"
echo "  Admin:  admin / admin123"
echo "  User:   akshay / akshay123"
echo ""
echo "  Admin panel: http://127.0.0.1:8000/admin"
echo "======================================="
echo ""
python manage.py runserver
