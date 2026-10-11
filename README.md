# OfficeSpace: weekly office desk booking

A small Django app for booking one desk for a Monday–Friday work week.

## Features
- One-page form for name, work email, Monday week start, desk 1–20 and optional note.
- Django ORM database model and admin interface.
- Prevents duplicate bookings for the same desk and week with a database uniqueness constraint.
- Public upcoming-bookings list shows only desk and week, not names or emails.
- Basic tests, Jenkins CI pipeline and Docker image build.

## Run locally (Python 3.10+)

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations bookings
python manage.py migrate
python manage.py test
python manage.py runserver
```

Open http://127.0.0.1:8000/

Create an admin user if you want to manage bookings at `/admin/`:

```bash
python manage.py createsuperuser
```

## Jenkins setup
1. Use a Jenkins agent with Python 3, Docker CLI/daemon, and the Workspace Cleanup plugin (`cleanWs`).
2. Add a Jenkins **Secret text** credential with ID `django-secret-key`.
3. Ensure the agent can access Docker.
4. Push the project to source control and create a Pipeline job pointing to `Jenkinsfile`.

Pipeline stages: checkout, dependency installation, Django checks/tests, static collection, Docker image build.

## Before production
- SQLite is suitable for a demo. Use PostgreSQL for production and configure it through environment settings.
- Set a strong `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=false`, and `DJANGO_ALLOWED_HOSTS`.
- Add HTTPS, authentication/authorization (such as company SSO), backups, monitoring, and a deployment stage.
- This demo does not authenticate employees; anyone who can reach the page can submit a booking. Add company login before internal production use.
