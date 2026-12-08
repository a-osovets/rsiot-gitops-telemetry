import os
import socket

from fastapi import FastAPI
from pydantic import BaseModel

APP_NAME = os.getenv("APP_NAME", "telemetry")
APP_VERSION = os.getenv("APP_VERSION", "dev")
STU_ID = os.getenv("STU_ID", "unset")
STU_VARIANT = os.getenv("STU_VARIANT", "unset")
MESSAGE = "telemetry v2"
ALERT_THRESHOLD_C = 30.0

app = FastAPI(title="SmartHome telemetry")


class Reading(BaseModel):
    device_id: str
    temperature_c: float


@app.get("/")
def root():
    return {
        "service": APP_NAME,
        "message": MESSAGE,
        "version": APP_VERSION,
        "student": STU_ID,
        "variant": STU_VARIANT,
        "pod": socket.gethostname(),
    }


@app.get("/health/live")
def health_live():
    return {"status": "alive"}


@app.get("/health/ready")
def health_ready():
    return {"status": "ready"}


@app.post("/readings")
def readings(body: Reading):
    return {
        "device_id": body.device_id,
        "temperature_c": body.temperature_c,
        "alert": body.temperature_c > ALERT_THRESHOLD_C,
    }
