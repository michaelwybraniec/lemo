# Lemo MCP server — preferred runtime via Compose (007).
# Build context: assistant/ (see compose.yaml)

FROM python:3.12-slim

RUN useradd --create-home --uid 10001 lemo
WORKDIR /app

COPY pyproject.toml ./
COPY src ./src

RUN pip install --no-cache-dir -e ".[mcp,dev]" \
    && chown -R lemo:lemo /app

USER lemo

ENV PYTHONUNBUFFERED=1 \
    LEMO_DATA_DIR=/app/data \
    LEMO_OUTPUTS_DIR=/app/outputs \
    LEMO_FRAMEWORK_PATH=/framework

EXPOSE 8000

CMD ["python", "-m", "lemo.adapters.mcp_stdio.server"]
