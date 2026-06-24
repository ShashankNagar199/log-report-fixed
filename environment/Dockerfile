FROM python:3.13-slim-bookworm

RUN pip install --no-cache-dir \
    pytest==8.4.1 \
    pytest-json-report

WORKDIR /app

COPY access.log /app/access.log