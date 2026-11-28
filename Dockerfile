FROM python:3.12-alpine

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN adduser -D -u 10001 appuser

COPY app.py .

USER appuser

EXPOSE 8080

CMD ["python", "app.py"]
