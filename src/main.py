from fastapi import FastAPI
import logging
from core.logging import setup_logging

setup_logging()
logger = logging.getLogger(__name__)
logger.info('Starting App')

app = FastAPI()


@app.get("/healthz/")
def health_check():
    return {"status": "ok"}