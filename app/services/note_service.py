
from app.models.note import Note
from app.schemas.note import (
    CategoryStat,
    NoteCreate,
    NoteResponse,
    NoteStatsResponse,
)


async def create_note(data: NoteCreate) -> NoteResponse:
    note = Note(
        title=data.title,
        content=data.content,
        category=data.category,
    )

    await note.insert()

    return NoteResponse(
        id=str(note.id),
        title=note.title,
        content=note.content,
        category=note.category,
        created_at=note.created_at,
    )


async def search_notes(query: str) -> list[NoteResponse]:
    collection = Note.get_pymongo_collection()

    cursor = collection.find(
        {"$text": {"$search": query}},
        {"score": {"$meta": "textScore"}},
    ).sort([("score", {"$meta": "textScore"})])

    results = await cursor.to_list(length=100)

    return [
        NoteResponse(
            id=str(item["_id"]),
            title=item["title"],
            content=item["content"],
            category=item["category"],
            created_at=item["created_at"],
        )
        for item in results
    ]


async def get_note_stats() -> NoteStatsResponse:
    collection = Note.get_pymongo_collection()

    total_notes = await collection.count_documents({})

    pipeline = [
        {
            "$group": {
                "_id": "$category",
                "count": {"$sum": 1},
            }
        },
        {
            "$sort": {"count": -1},
        },
    ]

    cursor = await collection.aggregate(pipeline)
    results = await cursor.to_list(length=None)

    categories = [
        CategoryStat(
            category=item["_id"],
            count=item["count"],
        )
        for item in results
    ]

    return NoteStatsResponse(
        total_notes=total_notes,
        categories=categories,
    )
