import logging
import time
from datetime import datetime, UTC
from typing import Dict

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

# ロギング設定
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="AI-Driven PM/PdM API",
    description="AIを活用したプロダクトマネジメントAPI",
    version="1.0.0"
)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    """リクエストとレスポンスをログに記録するミドルウェア"""
    start_time = time.time()

    logger.info(f"Request started: {request.method} {request.url.path}")

    response = await call_next(request)

    process_time = time.time() - start_time
    logger.info(
        f"Request completed: {request.method} {request.url.path} "
        f"- Status: {response.status_code} - Duration: {process_time:.3f}s"
    )

    return response


@app.get("/health", tags=["Health"])
async def health_check() -> Dict[str, str]:
    """
    ヘルスチェックエンドポイント

    アプリケーションの稼働状態を確認します。

    Returns:
        status: アプリケーションの状態 (ok)
        timestamp: チェック実行時刻 (ISO 8601形式)
        version: APIバージョン
    """
    logger.info("Health check requested")

    response = {
        "status": "ok",
        "timestamp": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "version": "1.0.0"
    }

    logger.debug(f"Health check response: {response}")

    return response


@app.get("/", tags=["Root"])
async def root() -> Dict[str, str]:
    """
    ルートエンドポイント

    APIの基本情報を返します。
    """
    logger.info("Root endpoint accessed")

    return {
        "message": "Welcome to AI-Driven PM/PdM API",
        "docs": "/docs",
        "health": "/health"
    }


if __name__ == "__main__":
    import uvicorn

    logger.info("Starting AI-Driven PM/PdM API server...")
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
