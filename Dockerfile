# syntax=docker/dockerfile:1
FROM python:3.12.11-slim
COPY --from=ghcr.io/astral-sh/uv:0.8.13 /uv /uvx /bin/

ADD . /app
WORKDIR /app

RUN uv sync --locked
CMD ["uv", "run", "src/main.py"]
