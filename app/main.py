from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.v1.router import router as v1_router
from app.core.errors import register_exception_handlers
from app.services.bible_api import BibleApiClient


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.bible_client = BibleApiClient()
    await app.state.bible_client.start()
    yield
    await app.state.bible_client.close()


app = FastAPI(title="Verse Topics API", version="1.0.0", lifespan=lifespan)
register_exception_handlers(app)

app.include_router(v1_router, prefix="/v1")
