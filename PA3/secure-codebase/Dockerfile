# AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
FROM python:3.13-slim-trixie@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7 AS builder
WORKDIR /build
COPY requirements.txt .
RUN python -m venv /opt/venv && /opt/venv/bin/pip install --no-cache-dir --require-hashes -r requirements.txt
FROM builder AS test
COPY requirements-test.txt .
RUN /opt/venv/bin/pip install --no-cache-dir --require-hashes -r requirements-test.txt
ENV PATH="/opt/venv/bin:$PATH" PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
COPY app ./app
COPY tests ./tests
COPY pyproject.toml .
CMD ["python", "-m", "pytest", "-q", "--junitxml=/evidence/pytest-postgres.xml"]
FROM python:3.13-slim-trixie@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7
ENV PATH="/opt/venv/bin:$PATH" PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /app
RUN useradd --uid 10001 --create-home app && mkdir -p /data/manuscripts && chown -R app:app /data
COPY --from=builder /opt/venv /opt/venv
RUN /opt/venv/bin/python -m pip uninstall -y setuptools wheel pip && /usr/local/bin/python -m pip uninstall -y setuptools wheel pip
COPY app ./app
USER app
EXPOSE 8000
CMD ["uvicorn", "app.main:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000", "--limit-concurrency", "32", "--timeout-keep-alive", "5"]
