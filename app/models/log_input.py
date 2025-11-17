from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class Log_input(BaseModel):
    log: str
    timestamp: Optional[datetime] = None
    source: Optional[str] = None
