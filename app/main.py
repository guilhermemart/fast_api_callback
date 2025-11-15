from fastapi import FastAPI
from app.models.log_input import Log_input

app = FastAPI(title="FastAPI Backend Template")


@app.get("/")
def root():
    return {"message": (
        "API running "
        "Send a log/text to the server "
        "POST http://localhost:8000/log "
        "BODY: {\'log\': \'Hello, World!\', "
        "\'timestamp\': \'2024-01-15T10:30:00\', "
        "\'source\': \'database_service\'}"
        )}


@app.post("/log")
def log(log_input: Log_input):
    log_input_dict = log_input.dict()
    print(
        "received: "
        f"timestamp: {log_input_dict['timestamp']}, "
        f"source: {log_input_dict['source']}, "
        f"log: {log_input_dict['log']} "
    )
    return {
        "action": "Log received",
        "log": log_input_dict
        }
