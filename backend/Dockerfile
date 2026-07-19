# Multi-stage build for optimal image size and security

# --- Stage 1: Build dependencies ---
FROM python:3.11-slim AS builder

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    POETRY_HOME="/opt/poetry" \
    POETRY_NO_INTERACTION=1 \
    POETRY_VIRTUALENVS_CREATE=true \
    POETRY_VIRTUALENVS_IN_PROJECT=true

# Add poetry to path
ENV PATH="$POETRY_HOME/bin:$PATH"

# Install system dependencies
RUN apt-get update && apt-get install --no-install-recommends -y \
    build-essential \
    curl \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Install Poetry (version pins are handled by pip or direct downloader)
RUN curl -sSL https://install.python-poetry.org | python3 -

WORKDIR /app

# Copy dependency specifications
COPY pyproject.toml ./

# Install production dependencies only (no dev dependencies, no root app)
RUN poetry install --only main --no-root


# --- Stage 2: Production image ---
FROM python:3.11-slim AS runner

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PATH="/app/.venv/bin:$PATH"

WORKDIR /app

# Install system runtime dependencies
RUN apt-get update && apt-get install --no-install-recommends -y \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Create a non-privileged system user for running the app
RUN groupadd -g 10001 appgroup && \
    useradd -r -u 10001 -g appgroup appuser

# Copy virtual environment from builder stage
COPY --from=builder /app/.venv /app/.venv

# Copy source code and database migrations config
COPY alembic.ini ./alembic.ini
COPY alembic ./alembic
COPY app ./app

# Adjust ownership to prevent root permission execution
RUN chown -R appuser:appgroup /app

USER appuser

EXPOSE 8000

# Start FastAPI application using uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
