# AI English Platform API

FastAPI tabanlı backend foundation. Bu aşama yalnızca uygulama iskeleti, yapılandırma, CORS, logging ve health endpoint'ini içerir.

## Stack

- Python
- FastAPI ve Uvicorn
- Pydantic ve pydantic-settings
- PostgreSQL, SQLAlchemy, Alembic ve psycopg
- Pytest, HTTPX ve Ruff

## Kurulum (Windows PowerShell)

```powershell
cd C:\Users\User\Desktop\english-ai-platform\backend
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
```

## Development server

```powershell
uvicorn app.main:app --host 0.0.0.0 --port 8001
```

Swagger: `http://localhost:8001/docs`
Health: `http://localhost:8001/api/health`

## Database migrations

```powershell
alembic current
alembic upgrade head
```

## Kontroller

```powershell
ruff check app tests
pytest
pytest --cov=app --cov-report=term-missing
```
