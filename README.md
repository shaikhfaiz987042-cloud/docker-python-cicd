# Docker + CI/CD Basics — Python Web App

A small DevOps portfolio project by **Faiz Shaikh** (BSc IT, Mumbai) showing the
basics of containerising an app and automating its checks with CI.

## What it does
- Tiny Python web app (standard library only, no dependencies)
  - `GET /` — service info
  - `GET /health` — health check used by Docker and CI
- `Dockerfile` — slim image, non-root user, built-in `HEALTHCHECK`
- `docker-compose.yml` — one-command local run with restart policy
- GitHub Actions CI (`.github/workflows/ci.yml`) — on every push:
  unit tests → Docker image build → container smoke test on `/health`

## Run it
```bash
docker compose up --build
curl http://localhost:8000/health
```

Without Docker:
```bash
python app.py
python -m unittest discover -s tests -v
```

## Skills shown
Docker, Docker Compose, GitHub Actions CI, health checks, non-root containers,
environment-based config, unit testing.

## Honest note
This is a learning/portfolio project built to practise DevOps fundamentals.
It is not a production system.
