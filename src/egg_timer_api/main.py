
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import time

app = FastAPI(title="Egg Timer API")

start_time = None
duration = 0


class TimerRequest(BaseModel):
    seconds: int = Field(gt=0)


@app.get("/")
def home():
    return {"message": "Egg Timer API is running"}


@app.post("/timer/start")
def start_timer(request: TimerRequest):
    global start_time, duration
    start_time = time.monotonic()
    duration = request.seconds
    return {"message": "Timer started", "duration": duration}


@app.get("/timer/status")
def timer_status():
    if start_time is None:
        return {"status": "stopped", "remaining_seconds": 0}

    remaining = max(0, duration - (time.monotonic() - start_time))

    return {
        "status": "finished" if remaining == 0 else "running",
        "remaining_seconds": round(remaining, 2),
    }


@app.post("/timer/stop")
def stop_timer():
    global start_time, duration

    if start_time is None:
        raise HTTPException(status_code=400, detail="No active timer")

    start_time = None
    duration = 0
    return {"message": "Timer stopped"}
