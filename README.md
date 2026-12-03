# Vehicle Parking Management System

A full-stack web app for managing parking lots, spots and reservations, with separate admin and user roles. Built with a Flask REST API, a Vue.js frontend and Celery background jobs.

Built for the Modern Application Development II course at IIT Madras (Sept 2025).

<!-- Add screenshots: create a docs/ folder, put images there, then uncomment:
![Admin dashboard](docs/admin-dashboard.png)
![User dashboard](docs/user-dashboard.png)
-->

## Features

- **Role-based access:** JWT login with separate admin and user permissions; passwords stored as salted hashes.
- **Admin:** create, edit and delete parking lots with an hourly rate and number of spots; view every spot's status, all users and summary charts.
- **User:** search lots, book a spot, park and release it, and view parking history and spending charts.
- **Automatic fees:** the cost of each stay is calculated from time parked and the lot's hourly rate.
- **Background jobs (Celery + Redis):**
  - On-demand CSV export of a user's parking history
  - Scheduled monthly email report for every user
  - Google Chat webhook alert when a new lot is added
- **API documentation:** OpenAPI spec in `backend/api.yaml`.

## Tech stack

| Layer | Tools |
|---|---|
| Backend | Python, Flask, Flask-SQLAlchemy, Flask-JWT-Extended |
| Database | SQLite |
| Background jobs | Celery, Redis |
| Frontend | Vue.js 3, Vue Router, Axios, Chart.js, Vite |

## Project structure

```
backend/
  app.py              Flask app, Celery setup and job schedule
  init_db.py          Creates tables and the admin account
  api.yaml            OpenAPI spec
  application/
    models.py         Users, lots, spots, reservations
    routes.py         REST API endpoints
    task.py           Celery jobs (CSV export, monthly report, webhook)
    mail.py           Email sending
    security.py       JWT setup
frontend/
  src/components/     Vue pages for admin and user
```

## Running locally

You need Python 3.10+, Node.js 18+ and Redis. Run each long-running command in its own terminal.

**1. Backend**

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # then edit .env with your own values
python init_db.py               # creates the database and admin account
flask run
```

**2. Redis and Celery**

```bash
redis-server
cd backend && celery -A app.celery worker --loglevel=info     # Windows: add --pool=solo
cd backend && celery -A app.celery beat --loglevel=info
```

Emails go to an SMTP server on `localhost:1025`. To see them locally, run [MailHog](https://github.com/mailhog/MailHog) and open `http://localhost:8025`.

**3. Frontend**

```bash
cd frontend
npm install
npm run dev
```

Open the URL Vite prints (usually `http://localhost:5173`). Log in as admin with the `ADMIN_EMAIL` and `ADMIN_PASSWORD` from your `.env`, or register a new user.

## Configuration

All secrets live in `backend/.env` (never committed). See `backend/.env.example`:

| Variable | Purpose |
|---|---|
| `JWT_SECRET_KEY` | Signs login tokens |
| `GCHAT_WEBHOOK_URL` | Google Chat space for new-lot alerts (optional; skipped if empty) |
| `ADMIN_EMAIL`, `ADMIN_PASSWORD` | Admin account created by `init_db.py` |
