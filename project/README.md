# Content Monitoring & Flagging System

## Project Overview
This is a backend system built using Django and Django REST Framework.
It monitors content using keywords and allows review of matched results.

---

## Tech Stack
- Python
- Django
- Django REST Framework
- SQLite

---

## Setup Instructions

1. Install dependencies:
pip install -r requirements.txt

2. Apply migrations:
python manage.py migrate

3. Run server:
python manage.py runserver

---

## API Endpoints

POST /keywords/  → Add keyword  
POST /scan/      → Run scan  
GET /flags/      → View flags  
PATCH /flags/{id}/ → Update status  

---

## Features
- Keyword based matching
- Flag generation
- Review system
- Suppression logic implemented

---

## Suppression Logic
If a flag is marked as irrelevant, it will not appear again unless content is updated.

---

## Assumptions
- Used mock data
- Simple matching logic

---

## Author
Nalini Prava swain