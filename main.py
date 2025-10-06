from fastapi import FastAPI
import datetime

app = FastAPI(
    title="Lab3 FastAPI Project",
    description="FastAPI Lab Project",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {"message": "Welcome to FastAPI"}

@app.get("/common/healthcheck")
def healthcheck():
    return {"status": "ok", "message": "Service is running"}

@app.get("/common/time")
def get_time():
    return {"server_time": datetime.datetime.now().isoformat()}