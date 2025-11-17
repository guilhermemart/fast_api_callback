import logging
from logging.handlers import RotatingFileHandler
import os

# Assegura que o diretório de logs existe
os.makedirs("logs", exist_ok=True)

# Configura o logger principal
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Formato dos logs
formatter = logging.Formatter(
    "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

# Handler para arquivo rotativo (5MB cada, até 5 arquivos)
file_handler = RotatingFileHandler(
    "logs/app.log",
    maxBytes=5_000_000,
    backupCount=5,
    encoding="utf-8"
)
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

# Handler para console
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)


def process_log(log, source, timestamp):
    log = (
        "received: "
        f"timestamp: {timestamp}, "
        f"source: {source}, "
        f"log: {log} "
    )
    logger.info(log)
    return log
