
from contextlib import asynccontextmanager

from beanie import init_beanie
from fastapi import FastAPI
from pymongo import AsyncMongoClient

from app.core.config import settings
from app.models.note import Note
from app.routers.notes import router as notes_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    client = AsyncMongoClient(settings.MONGODB_URL)

    await client.admin.command("ping")

    await init_beanie(
        database=client[settings.DATABASE_NAME],
        document_models=[Note],
    )

    app.state.mongodb_client = client

    yield

    await client.close()


app = FastAPI(
    title="MongoDB Notes API",
    description="A REST API for managing and searching notes using MongoDB.",
    version="1.0.0",
    lifespan=lifespan,
)


app.include_router(notes_router)


@app.get("/")
async def root():
    return {
        "message": "Welcome to MongoDB Notes API",
        "documentation": "/docs",
    }
