# kenbun-workspace-uv

A public, immutable external fixture for Kenbun project-detection tests.

## Purpose

A uv workspace with FastAPI and Django applications plus a shared Python library.

## Expected application projection

- apps/api — FastAPI application
- apps/admin — Django application
- packages/shared — excluded; library only

## Run

```sh
uv sync
uv run --directory apps/api fastapi dev main.py
uv run --directory apps/admin python manage.py runserver
```

Generated outputs and dependency directories are intentionally not committed.
