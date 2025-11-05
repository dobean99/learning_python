# 1) Build stage (faster installs, reproducible wheels)
FROM python:3.11-slim AS builder
WORKDIR /app
RUN pip install --upgrade pip
COPY requirements.txt .
RUN pip wheel --no-cache-dir --wheel-dir=/wheels -r requirements.txt

# 2) Runtime
FROM python:3.11-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1
# system deps (if needed): RUN apt-get update && apt-get install -y --no-install-recommends build-essential
COPY --from=builder /wheels /wheels
RUN pip install --no-cache-dir /wheels/*

# copy app code
COPY app ./app
COPY .env ./.env

# default command is overridden per service in docker-compose
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
