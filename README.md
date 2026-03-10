# Skin-Type and Allergy-Aware Skincare Routine Web App

Final-year dissertation project.

## Tech Stack

- Backend: Django (Python)
- Database: MySQL
- Frontend: HTML/CSS with Bootstrap
- Features: User auth, profile with skin type & allergies, rule-based remedy recommender, hydration tracker, daily streak, PDF export

## Setup

1. Clone repo: `git clone https://github.com/sanbisubedi/skincare_app.git`
2. Create & activate venv: `python -m venv venv` → `.\venv\Scripts\Activate.ps1`
3. Install deps: `pip install django pymysql`
4. Configure `skincare_app/settings.py` with your MySQL credentials
5. Create DB: `CREATE DATABASE skincare_db CHARACTER SET utf8mb4;`
6. Migrate: `python manage.py makemigrations && python manage.py migrate`
7. Run: `python manage.py runserver`

## Current Status

- User auth (admin panel working)
- Models: Ingredient, Remedy, Profile, CheckIn
- MySQL connection with PyMySQL compatibility fix
