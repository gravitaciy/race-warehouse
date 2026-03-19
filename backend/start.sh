#!/bin/sh
echo "Running alembic migrations..."
alembic upgrade head

exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

