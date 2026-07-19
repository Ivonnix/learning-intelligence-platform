# Learning Intelligence Platform - Backend

This repository contains the backend service for the Learning Intelligence Platform, built using Python and FastAPI, designed following the principles of Clean Architecture and Domain-Driven Design (DDD).

---

## 🏗️ Architecture & Project Layout

The codebase strictly adheres to standard Clean Architecture layers:
- **`app/config/`**: Holds environment settings and Pydantic configuration models.
- **`app/core/`**: System-wide abstractions, utilities, exceptions, security primitives, and central DI annotations.
- **`app/database/`**: Database engine configurations, session lifecycle management, and Alembic migrations.
- **`app/middleware/`**: System-wide ASGI request interception (Request ID injection, Exception translation).
- **`app/api/`**: Unified REST API routers and controller endpoints (separated by version, e.g., `/api/v1`).
- **`app/schemas/`**: Pydantic schemas for data validation and serialization.

---

## 🛠️ Prerequisites

- **Python**: `^3.11`
- **Poetry**: For package and virtual environment management.
- **Docker & Docker Compose**: For local containerized infrastructure (Postgres, Redis).

---

## 🚀 Getting Started

### 1. Environment Configuration

Clone the environment variable example file and adjust credentials if needed:
```bash
cp .env.example .env
```

### 2. Local Setup (Poetry)

Install the project dependencies inside a local virtual environment:
```bash
poetry install
```

### 3. Spin Up Infrastructure

Start local PostgreSQL and Redis servers using Docker Compose:
```bash
docker compose up -d
```

### 4. Run the Development Server

Start the Uvicorn ASGI server in reload mode:
```bash
poetry run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The server will be available at `http://127.0.0.1:8000`. You can visit `http://127.0.0.1:8000/docs` to view the interactive OpenAPI documentation.

---

## 🧪 Testing

We use `pytest` with `pytest-asyncio` for executing unit and integration tests.

Run the test suite using Poetry:
```bash
poetry run pytest
```

---

## 🛡️ Code Quality & Static Analysis

The project enforces high code quality standards through `ruff`, `black`, and `mypy` (strict mode).

### Run Linter (`ruff`)
```bash
poetry run ruff check .
```

### Run Formatter (`black`)
```bash
poetry run black --check .
```

### Run Type Checks (`mypy`)
```bash
poetry run mypy .
```

---

## 🐳 Docker Deployment

To build and run the production image locally:
```bash
docker build -t lip-backend .
docker run -p 8000:8000 lip-backend
```
