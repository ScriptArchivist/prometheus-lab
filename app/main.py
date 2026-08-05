import random
import time

from fastapi import FastAPI
from fastapi.responses import Response
from prometheus_client import (
    generate_latest,
    CONTENT_TYPE_LATEST,
)

from app.metrics import (
    REQUEST_COUNTER,
    ACTIVE_USERS,
    REQUEST_DURATION,
    PAYLOAD_SIZE,
)

app = FastAPI()


@app.get("/")
def root():
    return {
        "status": "ok"
    }


@app.get("/work")
def work():

    REQUEST_COUNTER.inc()

    ACTIVE_USERS.set(random.randint(1, 50))

    duration = random.uniform(0.1, 1.5)

    REQUEST_DURATION.observe(duration)

    payload = random.randint(500, 5000)

    PAYLOAD_SIZE.observe(payload)

    time.sleep(duration)

    return {
        "message": "done"
    }


@app.get("/metrics")
def metrics():
    return Response(
        generate_latest(),
        media_type=CONTENT_TYPE_LATEST,
    )