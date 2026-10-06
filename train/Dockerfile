FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN useradd --create-home --uid 1000 appuser \
    && mkdir /model \
    && chown appuser:appuser /model

COPY requirements-train.txt .
RUN pip install --no-cache-dir -r requirements-train.txt

COPY main-train.py .

USER appuser

CMD ["python","main-train.py"]
