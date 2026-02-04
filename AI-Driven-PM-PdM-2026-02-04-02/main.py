import logging
import os
import sys
from contextlib import asynccontextmanager
from datetime import datetime, UTC
from typing import AsyncIterator
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import uvicorn

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s"
LOG_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format=LOG_FORMAT,
    datefmt=LOG_DATE_FORMAT,
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("app.log", mode="a", encoding="utf-8")
    ]
)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    logger.info("=" * 60)
    logger.info("Application startup initiated")
    logger.info(f"FastAPI version: {app.version}")
    logger.info(f"Application title: {app.title}")
    logger.info(f"Log level: {LOG_LEVEL}")
    logger.info("=" * 60)
    yield
    logger.info("=" * 60)
    logger.info("Application shutdown initiated")
    logger.info("Cleanup completed successfully")
    logger.info("=" * 60)


app = FastAPI(
    title="Health Check API",
    version="1.0.0",
    lifespan=lifespan
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"Incoming request: {request.method} {request.url.path}")
    logger.debug(f"Request headers: {dict(request.headers)}")

    response = await call_next(request)

    logger.info(f"Response status: {response.status_code}")
    return response


@app.get("/health")
async def health_check():
    logger.info("Health check endpoint accessed")

    response_data = {
        "status": "healthy",
        "timestamp": datetime.now(UTC).isoformat(),
        "service": "API Server",
        "version": app.version
    }

    logger.debug(f"Health check response data: {response_data}")
    logger.info("Health check completed successfully")

    return JSONResponse(content=response_data, status_code=200)


if __name__ == "__main__":
    logger.info("Starting uvicorn server on 0.0.0.0:8000")
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level=LOG_LEVEL.lower()
    )
