# --- Stage 1: Builder ---
FROM python:3.14-slim AS builder
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

ENV UV_PYTHON_DOWNLOADS=0 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy

WORKDIR /app

RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --frozen --no-install-project --no-editable

COPY . /app
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-editable

FROM python:3.14-slim

RUN useradd --create-home --shell /bin/bash appuser && \
    mkdir -p /etc/restson && \
    chown appuser:appuser /etc/restson

COPY --from=builder --chown=appuser:appuser /app/.venv /app/.venv

COPY --chown=appuser:appuser --from=builder /app/default/config /etc/restson/

COPY --chown=appuser:appuser --from=builder /app/src/restson /app/restson

ENV PATH="/app/.venv/bin:$PATH" \
    RESTSON_CONFIG="/etc/restson/restson.json"

USER appuser
EXPOSE 8000

# --host 0.0.0.0 is mandatory so Docker can forward traffic to port 8000
CMD ["uvicorn", "restson:app", "--host", "0.0.0.0", "--port", "8000"]
