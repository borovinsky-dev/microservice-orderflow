from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.models.base import Base
from app.db.db_connection import engine
from app.api.auth import router as auth_router

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Database engine starting")

    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

    yield

    logger.info("Database engine ending")
    await engine.dispose()


def create_app() -> FastAPI:
    app = FastAPI(lifespan=lifespan)

    # app.add_middleware(
    #     CORSMiddleware,
    #     allow_origins=["http://localhost:5173"],
    #     allow_credentials=True,
    #     allow_methods=["*"],
    #     allow_headers=["*"],
    # )

    app.include_router(auth_router)

    return app


app = create_app()
