# RelayOps

RelayOps is a backend platform for reliable webhook delivery and event processing.

The first sprint establishes the FastAPI application, configuration management,
database engine setup, health endpoints, and automated tests.

## Technology

- Python 3.11+
- FastAPI and Uvicorn
- Pydantic Settings
- SQLAlchemy 2
- PostgreSQL with psycopg 3
- Alembic
- Pytest and HTTPX
- Ruff

## Project structure

```text
relayops/
├── app/
│   ├── api/
│   │   ├── routes/
│   │   │   ├── health.py
│   │   │   └── system.py
│   │   └── router.py
│   ├── core/
│   │   └── config.py
│   ├── db/
│   │   ├── base.py
│   │   └── database.py
│   └── main.py
├── tests/
│   ├── test_health.py
│   └── test_system.py
├── .env.example
├── .gitignore
├── pyproject.toml
└── requirements.txt
```

## Run locally (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python -m uvicorn app.main:app --reload
```

If Python 3.11 is not installed, use an installed supported Python version (3.11 or
newer) and create the environment with `py -m venv .venv`.

## Verify the API

Open these URLs after starting the server:

- http://127.0.0.1:8000/
- http://127.0.0.1:8000/api/v1/health
- http://127.0.0.1:8000/api/v1/system/info
- http://127.0.0.1:8000/docs

## Run tests and lint

```powershell
python -m pytest
python -m ruff check .
```

## Database note

The SQLAlchemy engine is configured from `DATABASE_URL`. Creating the engine does not
connect to PostgreSQL immediately. Database-backed features and migrations will be
introduced in the next database-focused task. The health endpoint currently checks
the API process only; it does not claim that PostgreSQL is available.

## Security

- Copy `.env.example` to `.env` for local configuration.
- Never commit `.env` or real credentials.
- `/api/v1/system/info` exposes only non-sensitive service metadata.
