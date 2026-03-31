# ClassGrid — Academic Timetable Manager

A professional, full-stack class timetable manager built with Flask and Supabase.

## Features

- **Weekly Grid View** — Visual calendar-style layout showing classes per day/hour
- **List View** — Sortable list with edit & delete actions
- **Add / Edit / Delete** — Full CRUD with real-time feedback
- **Color-coded Classes** — Assign a color to each class for quick identification
- **Live Search** — Filter classes by name, subject, or teacher
- **Stats Dashboard** — Total classes, unique subjects, active days, weekly hours
- **Responsive** — Mobile-friendly list view on smaller screens

## Stack

| Layer     | Tech                        |
|-----------|-----------------------------|
| Backend   | Python 3.12, Flask, Gunicorn|
| Database  | Supabase (PostgreSQL)       |
| Frontend  | Vanilla HTML/CSS/JS         |
| Container | Docker                      |

## Supabase Table Schema

Run this in your Supabase SQL editor:

```sql
create table timetable (
  id          bigserial primary key,
  class_name  text not null,
  subject     text not null,
  day_of_week int  not null check (day_of_week between 0 and 4),
  start_time  time not null,
  end_time    time not null,
  room        text,
  teacher     text,
  color       text default '#c8a96e',
  created_at  timestamptz default now()
);
```

## Setup

```bash
# 1. Clone & configure
cp .env.example .env
# Fill in SUPABASE_URL and SUPABASE_KEY

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run locally
python app.py

# 4. Or with Docker
docker build -t classgrid .
docker run -p 5000:5000 --env-file .env classgrid
```

## API Endpoints

| Method | Path              | Description          |
|--------|-------------------|----------------------|
| GET    | `/`               | Serve the UI         |
| GET    | `/get`            | Fetch all classes    |
| POST   | `/add`            | Add a new class      |
| PUT    | `/update/<id>`    | Edit a class         |
| DELETE | `/delete/<id>`    | Delete a class       |
