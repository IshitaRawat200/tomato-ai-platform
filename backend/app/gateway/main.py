from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy import text

from app.shared.config import settings
from app.shared.redis_client import redis_client
from app.database.connection import engine

@asynccontextmanager
async def lifespan(app: FastAPI):

    print("Starting Tomato AI Gateway...")

    yield

    await redis_client.aclose()
    await engine.dispose()

    print("Tomato AI Gateway stopped.")

app = FastAPI(
    title=settings.APP_NAME,
    description="OpenAI-compatible LLM Gateway",
    version="1.0.0",
    lifespan=lifespan
)

@app.get("/")
async def root():
    return {
        "message": "Welcome to Tomato AI Gateway",
        "version": "1.0.0"
    }

@app.get("/health")
async def health_check():

    status = {
        "gateway": "healthy",
        "postgres": "unhealthy",
        "redis": "unhealthy"
    }

    try:
        async with engine.connect() as connection:
            await connection.execute(text("SELECT 1"))

        status["postgres"] = "healthy"

    except Exception:
        pass

    try:
        await redis_client.ping()
        status["redis"] = "healthy"

    except Exception:
        pass

    is_healthy = all(
        value == "healthy"
        for value in status.values()
    )

    return JSONResponse(
        status_code=200 if is_healthy else 503,
        content=status
    )