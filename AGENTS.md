# AGENTS.md

> This is a **template repository**. When you clone it to start a real project, rewrite this file to describe that app — these notes describe the scaffold, not a live product.

## Project Overview

A minimal Flask scaffold with a SQLite storage layer, Jinja/Pico/HTMX frontend, Docker-based local workflow, and a GitHub Actions deploy pipeline. The demo `notes` feature exists only to show the wiring from route → schema → storage → template.

Main stack:

- Flask app factory in `app/__init__.py`
- Server-rendered Jinja templates in `app/templates/`
- SQLite access in `app/storage/`
- Pydantic form schemas in `app/schemas/`
- Demo routes in `app/routes/pages.py` and `app/routes/notes.py`

## Local Development

This project is set up to use Docker for local development.

Primary commands:

- `cp .env.example .env`
- `make dev` to start the app
- `make test` to run the pytest suite in Docker
- `make shell` to open a shell in the app container
- `make down` to stop local containers

**For LLM agents (Claude, Codex, etc.):** default to running tests and any
other repo code through Docker (`make test`, `make shell`, or the underlying
`docker compose` commands). Do not fall back to `python`, `pytest`, `pip`, or
`uv` on the host — the host Python environment is not guaranteed to exist or
to match the Docker image's dependencies. If a Docker command fails, debug
the container setup; do not work around it by running on the host.

Underlying Compose usage:

- local development uses `docker compose -f compose.yml -f compose.dev.yml up`
- production uses `docker compose -f compose.yml -f compose.prod.yml up -d`

Notes:

- The app runs on `http://localhost:8080`
- The SQLite database lives at `data/app.db` (bind-mounted into the container)
- Do not assume a host Python environment is available or correct

## Environment

Required environment variables in `.env`:

- `SECRET_KEY`
- `FLASK_ENV` (defaults to `development` locally, `production` on the VM)

Optional:

- `DATABASE_PATH` (defaults to `data/app.db`)

`app/__init__.py` rejects the default `SECRET_KEY` in production.

## Testing

Run:

- `make test`

Each test gets an isolated SQLite DB under a pytest `tmp_path`.

When changing routing, storage, or config, add or update tests under `tests/`.

## Key Files

- `compose.yml`: shared Compose settings
- `compose.dev.yml`: local app and test runner overrides
- `compose.prod.yml`: production VM overrides
- `Dockerfile`: shared image for app and tests
- `Makefile`: standard developer entrypoints
- `app/config.py`: app config classes
- `app/__init__.py`: app factory and startup validation (calls `init_db`)
- `app/storage/db.py`: SQLite connection management and schema init
- `app/storage/notes.py`: demo CRUD — replace with your domain
- `README.md`: user-facing setup notes

## Deployment

The `.github/workflows/deploy.yml` workflow is **disabled in this template** — it only runs via `workflow_dispatch`. When using the template for a real project:

1. Uncomment the `push:` trigger in the workflow.
2. Replace `flask-app` in the `/srv/flask-app/...` paths with your project name.
3. Set `DEPLOY_HOST`, `DEPLOY_USER`, `DEPLOY_SSH_KEY` (optionally `DEPLOY_PORT`, `GHCR_USERNAME`, `GHCR_TOKEN`) as repo secrets.

See `README.md` for the full VM setup and rollback story.

## Implementation Notes

- `ProxyFix` is enabled so callback URLs and scheme handling work correctly behind proxies
- The SQLite schema is created on startup via `CREATE TABLE IF NOT EXISTS`
- No auth is included — add one (Flask-Login, Authlib, Google OAuth, etc.) at the marked extension point in `app/__init__.py`

## Working Style For Future Sessions

- Prefer small, surgical changes
- Preserve the Docker-only local workflow
- Update `README.md` when changing setup, commands, or env requirements
- Verify meaningful changes with `make test`
