FROM python:3.10-slim

WORKDIR /app

# VERY IMPORTANT: make /app discoverable by Python
ENV PYTHONPATH=/app

COPY requirements.txt .
RUN pip install --no-cache-dir --default-timeout=100 -r requirements.txt


COPY src ./src
COPY tests ./tests

CMD ["python", "-m", "uvicorn", "src.app:app", "--host", "0.0.0.0", "--port", "8000"]
