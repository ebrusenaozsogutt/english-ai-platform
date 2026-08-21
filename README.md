# AI English Platform

**Current status:** Stage 1 — Foundation Complete
**CI:** GitHub Actions

AI English Platform; AI destekli İngilizce öğrenme, sınav hazırlığı ve sosyal pratik deneyimleri için web ve mobil istemcileri destekleyecek bir platform foundation'ıdır.

## Stack

### Frontend

- Next.js 16
- React 19
- TypeScript
- Tailwind CSS
- React Hook Form
- Zod
- TanStack Query
- Vitest
- Testing Library

### Backend

- Python 3.12
- FastAPI
- Pydantic
- SQLAlchemy 2
- Alembic
- PostgreSQL
- Redis
- Pytest
- Ruff

### Infrastructure

- Docker
- Docker Compose
- GitHub Actions

## Repository structure

```text
english-ai-platform/
├── apps/
│   ├── web/              # Next.js application
│   └── mobile/           # Mobile placeholder
├── backend/              # FastAPI application
├── packages/
│   ├── api-client/
│   ├── types/
│   ├── validation/
│   └── shared/
├── data/
│   ├── vocabulary/
│   ├── grammar/
│   ├── reading/
│   └── exams/
├── docs/
├── docker/
├── .github/workflows/
└── docker-compose.yml
```

## Local development ports

| Service | Port |
| --- | --- |
| Local frontend | 3000 |
| Docker frontend | 3001 |
| Backend | 8001 |
| Local PostgreSQL | 5432 |
| Docker PostgreSQL | 5433 |
| Local Redis | 6379 |
| Docker Redis | 6380 |

## Backend development

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --host 0.0.0.0 --port 8001
```

Swagger: `http://localhost:8001/docs`
Health: `http://localhost:8001/api/health`

## Frontend development

```powershell
cd apps\web
npm run dev
```

Open `http://localhost:3000`.

## Quality commands

Backend:

```powershell
cd backend
ruff check app tests
pytest
pytest --cov=app --cov-report=term-missing
```

Frontend:

```powershell
cd apps\web
npm run lint
npm run test
npm run build
```

## Docker

Docker Compose is an alternative to the local development services.

```powershell
docker compose build
docker compose up -d postgres redis
docker compose up -d backend
docker compose exec backend alembic upgrade head
docker compose up -d web
docker compose down
```

Docker frontend: `http://localhost:3001`

## CI

GitHub Actions runs backend lint, tests, coverage and migrations; frontend lint, tests and build; plus Docker Compose config and image builds on every push and pull request targeting `main`.

## Environment

Copy `.env.example` to `.env` for local development. Keep `.env` local; it is ignored by Git and must not contain committed secrets.
