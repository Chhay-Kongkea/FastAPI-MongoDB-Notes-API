
from fastapi import APIRouter, HTTPException, Query, status
from pymongo.errors import PyMongoError

from app.schemas.note import (
    NoteCreate,
    NoteResponse,
    NoteStatsResponse,
)
from app.services.note_service import (
    create_note,
    search_notes,
    get_note_stats,
)


router = APIRouter(prefix="/notes", tags=["Notes"])


@router.post(
    "",
    response_model=NoteResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_note_endpoint(data: NoteCreate):
    try:
        return await create_note(data)
    except PyMongoError:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database operation failed",
        )


@router.get("/search", response_model=list[NoteResponse])
async def search_notes_endpoint(
    q: str = Query(min_length=1, max_length=100),
):
    try:
        results = await search_notes(q)

        if not results:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No matching notes found",
            )

        return results

    except PyMongoError:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database operation failed",
        )


@router.get("/stats", response_model=NoteStatsResponse)
async def note_stats_endpoint():
    try:
        return await get_note_stats()
    except PyMongoError:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database operation failed",
        )
