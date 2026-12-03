FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app/src

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src

RUN useradd --create-home appuser
USER appuser

EXPOSE 8000

# Hosts such as Render tell the container which port to use through $PORT.
CMD ["sh", "-c", "uvicorn resumeround.api:app --host 0.0.0.0 --port ${PORT:-8000}"]