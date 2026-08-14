# TaskFlow

A small full-stack task board built with React and Django.

## Stack
React + JavaScript, Django + Django REST Framework, SQLite, CSS.

## Features
Create, edit, delete and move tasks; priority filtering; backend title validation; persistent SQLite data; seed data; backend tests; database queries.

## Backend
```bash
cd backend
python -m venv venv
```

Windows:
```bash
venv\Scripts\activate
```

macOS/Linux:
```bash
source venv/bin/activate
```

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data
python manage.py runserver
```

API: http://127.0.0.1:8000

## Frontend
In another terminal:
```bash
cd frontend
npm install
npm run dev
```

Open the Vite URL, normally http://localhost:5173.

## Tests
From `backend`:
```bash
python manage.py test
```

The tests cover empty-title validation, moving a task, and the task-count database query.

## Database
The relationship is Board -> Column -> Task. `schema.sql` contains the schema and the two non-trivial SQL queries requested by the assignment.

## Decisions
The project is intentionally small. A dropdown is used for moving tasks instead of drag-and-drop so the core feature stays reliable. Login, multiple users, real-time updates and file uploads are not included because they are outside the assignment scope.

## If I had more time
I would add drag-and-drop or title search, more API tests, and deployment.

## Time spent
Approximately 5-6 hours including backend, frontend, tests and documentation.
