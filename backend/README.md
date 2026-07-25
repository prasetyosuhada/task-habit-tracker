# Backend

This backend uses uv for dependency management.

## Setup

From the project root:

```bash
cd backend
uv sync
```

## Run locally

```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
