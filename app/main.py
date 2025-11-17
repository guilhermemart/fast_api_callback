from fastapi import FastAPI, status
from app.models.log_input import Log_input
import logging
from app.service import process_log
from datetime import datetime

app = FastAPI(title="FastAPI Callback")
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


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


@app.post("/log", status_code=status.HTTP_201_CREATED)
def log(log_input: Log_input):
    log_input_dict = log_input.model_dump()
    log_message = log_input_dict.get('log', 'unknown')
    source = log_input_dict.get('source', 'unknown')
    timestamp_received = log_input_dict.get('timestamp')
    if timestamp_received:
        timestamp_received = timestamp_received.isoformat()
    else:
        timestamp_received = "unknown"
    _ = process_log(log_message, source, timestamp_received)
    return {
        "action": f"Log received {datetime.now().isoformat()}",
        "log": log_input_dict
        }
