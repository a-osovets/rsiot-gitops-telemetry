FROM python:3.12-alpine

ARG APP_VERSION=dev

LABEL org.bstu.course="RSIOT" \
      org.bstu.variant="26" \
      org.bstu.slug="230265-v26"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    APP_VERSION=$APP_VERSION \
    APP_PORT=8106

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

USER 10001:10001

EXPOSE 8106

CMD ["sh", "-c", "exec uvicorn main:app --host 0.0.0.0 --port $APP_PORT"]
