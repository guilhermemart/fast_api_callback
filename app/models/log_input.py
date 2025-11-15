from pydantic import BaseModel
from datetime import datetime


class Log_input(BaseModel):
    log: str
    timestamp: datetime
    source: str
