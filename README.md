# docker-lab

Containerized Python (Flask) API with Redis, built to practice production-style Docker.

- Multi-stage Linux build on python:3.12-slim
- Runs as non-root user (UID 10001), with a HEALTHCHECK
- Docker Compose: Redis on a private network with no published port
- Config through environment variables (12-factor)

## Run it
    docker compose up -d --build
    curl localhost:8080
