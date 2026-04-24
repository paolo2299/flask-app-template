# Flask App Template

> ⚠ This is a **template repository**, not a running application. Clone it (or use "Use this template" on GitHub), rename `flask-app` to your project name, and build your real app on top.

## What this is

A minimal Flask scaffold that ships with the pieces most new web apps need:

- Flask app factory + blueprint routes
- SQLite storage layer using the stdlib `sqlite3` module
- Pydantic v2 for form validation
- Server-rendered Jinja templates with Pico CSS + HTMX
- Docker Compose for local dev and production
- GitHub Actions → GHCR → SSH VM deploy pipeline (disabled by default in this template)
- Pytest suite that runs in the same Docker image

The demo feature is a tiny `notes` entity (title + body) so you can see the wiring from route → Pydantic form → SQLite storage → Jinja template. Delete it once you start your real domain.

## Stack

- Python 3.12, Flask 3, gunicorn
- SQLite (`data/app.db`)
- Pico CSS, HTMX
- Docker Compose
- GitHub Actions, GHCR

## How to use as a template

1. Clone this repo (or use the "Use this template" button on GitHub) into a new repo.
2. Rename the project globally. Find-and-replace `flask-app` everywhere — at minimum:
   - `Makefile` (`IMAGE_NAME`)
   - `compose.yml`, `compose.dev.yml`, `compose.prod.yml` (service name, bind-mount path)
   - `.github/workflows/deploy.yml` (`/srv/flask-app/...`)
   - Branding in `app/templates/base.html` and `app/templates/index.html`
3. Replace the demo `notes` feature with your real domain:
   - Update `SCHEMA` in `app/storage/db.py`
   - Replace `app/storage/notes.py`
   - Replace `app/schemas/forms.py`
   - Replace `app/routes/notes.py` (and register your blueprint in `app/__init__.py`)
   - Replace the templates under `app/templates/notes/`
4. Enable auto-deploy on push to `main` by uncommenting the `push:` trigger in `.github/workflows/deploy.yml`.
5. Add GitHub repository secrets:
   - `DEPLOY_HOST`, `DEPLOY_USER`, `DEPLOY_SSH_KEY`, optionally `DEPLOY_PORT`
   - `GHCR_USERNAME`, `GHCR_TOKEN` if the GHCR package is private
6. Prepare the VM (see **Deploy** below).

## Local development

Docker is the only supported local runtime. There is no expectation of a working host Python environment.

```bash
cp .env.example .env
make dev
```

The app runs at http://localhost:8080 with Flask hot reload.

Useful targets:

- `make dev` — start the app
- `make test` — run pytest inside Docker
- `make typecheck` — run mypy on host (needs `pip install -r requirements-dev.txt` locally if you want this outside Docker)
- `make shell` — open a shell in the app container
- `make down` — stop and remove local containers

If `.env` is missing, the Make targets fall back to `.env.example` so teardown still works in a fresh checkout.

## Project layout

```
app/
  __init__.py              # Flask app factory
  config.py                # Dev/Prod configuration
  storage/
    db.py                  # SQLite connection + schema init
    notes.py               # Demo CRUD — replace with your domain
  routes/
    pages.py               # Static "/" and "/about" pages
    notes.py               # Demo notes routes
  schemas/
    forms.py               # NoteForm (Pydantic)
  templates/               # Jinja2 templates (Pico CSS + HTMX)
  static/css/app.css       # Custom styles
data/                      # SQLite database lives here (bind-mounted)
tests/                     # Pytest suite
compose.yml                # Shared Compose settings
compose.dev.yml            # Local development + test overrides
compose.prod.yml           # Production VM overrides
.github/workflows/deploy.yml  # Deploy pipeline (disabled in template)
```

## Where to customize

- **Database schema**: `app/storage/db.py` (`SCHEMA`)
- **Dependencies**: `requirements.txt`, `requirements-dev.txt`
- **Brand / navigation**: `app/templates/base.html`
- **Home copy**: `app/templates/index.html`, `app/templates/about.html`
- **Auth**: no auth ships by default. Add Flask-Login, Authlib, or a Google-OAuth blueprint in `app/__init__.py` where the comment marker is.

## Deploy

The production Compose overlay is designed for a single-VM setup where Caddy (or another reverse proxy) publishes public ports and the Flask service stays private on a shared Docker network.

### One-time VM setup

```bash
sudo install -d -o deploy -g deploy -m 0755 /srv/flask-app /srv/flask-app/app /srv/flask-app/data
cd /srv/flask-app/app
git clone git@github.com:YOUR_GITHUB_USER/YOUR_REPO.git flask-app
```

Create a production `.env` at `/srv/flask-app/app/flask-app/.env`:

```dotenv
SECRET_KEY=a_long_random_secret
FLASK_ENV=production
IMAGE_NAME=ghcr.io/your-github-user/your-repo-name
```

Create the shared Docker network if it does not already exist:

```bash
docker network create web
```

Add a Caddy route that proxies to the internal service name:

```caddy
myapp.example.com {
    reverse_proxy flask-app:8080
}
```

### Automatic deploys

Once you've uncommented the `push:` trigger in the workflow and set the required GitHub secrets, every merge to `main`:

1. runs `make test` in GitHub Actions
2. builds a Docker image and pushes it to GHCR tagged with the commit SHA
3. SSHes into the VM
4. runs `docker compose -f compose.yml -f compose.prod.yml pull && up -d`

### Manual deploy helpers

From a checkout on the VM:

- `make prod-start` — start the production stack
- `make prod-stop` — stop without removing
- `make prod-restart` — restart the container

### Rollback

Images are tagged with commit SHA, so rollback is:

```bash
cd /srv/flask-app/app/flask-app
export IMAGE_TAG=<older-commit-sha>
docker compose -f compose.yml -f compose.prod.yml pull
docker compose -f compose.yml -f compose.prod.yml up -d
```
