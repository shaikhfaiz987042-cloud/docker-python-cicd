# Small, secure base image
FROM python:3.12-slim

# Run as a non-root user (security best practice)
RUN useradd --create-home appuser
WORKDIR /app

COPY app.py .

USER appuser
EXPOSE 8000
ENV PORT=8000 SERVICE_NAME=faiz-devops-demo APP_VERSION=1.0.0

# Docker can tell if the app inside is actually healthy
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1

CMD ["python", "app.py"]
