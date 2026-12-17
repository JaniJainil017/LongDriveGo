# LongDriveGo

Django starter for the LongDriveGo car rental website and API.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py migrate
python manage.py runserver
```

Open `http://localhost:8000/`. The starter uses SQLite when `DB_NAME` is unset. To use PostgreSQL, set `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT` in the environment before running migrations.

## Endpoints

- `GET /` — responsive LongDriveGo base page
- `GET /api/health` — `{"status":"ok"}`
- `/admin/` — Django admin

Tailwind CSS is loaded from its browser CDN in the base template, so a separate CSS build step is not needed for this scaffold.

## Data model

- `users` — Django user accounts
- `web_cars` — rental fleet
- `web_hubs` — pickup and return locations
- `web_bookings` — links a user and car to pickup and return hubs
- `web_handovers` — pickup/return inspections attached to bookings and staff users

Run `python manage.py makemigrations` after model changes, then `python manage.py migrate`.

## Web areas

`web/public-website`, `web/user-panel`, `web/staff-panel`, and `web/web-admin` are reserved for their respective interfaces. Shared templates and static assets live in `web/shared-ui`.
