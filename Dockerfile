FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src
COPY web ./web
COPY programs ./programs
COPY run_debugger.py .
COPY pyproject.toml .

EXPOSE 5000

CMD ["python", "web/app.py"]
