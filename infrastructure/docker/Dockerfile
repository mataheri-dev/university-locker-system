FROM python:3.12-slim
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd --create-home locker && chown locker /app
COPY . .
USER locker
CMD ["sh", "-ec", "alembic upgrade head && python -m services.seed && exec uvicorn services.main:app --host 0.0.0.0 --port 8000 --log-config logging.json --no-access-log"]
