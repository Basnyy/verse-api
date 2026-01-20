from __future__ import annotations

import json
from functools import lru_cache

from fastapi import APIRouter, Depends, HTTPException, Query

from app.core.settings import settings
from app.deps import get_bible_client
from app.schemas import TopicVersesResponse, Verse
from app.services.bible_api import BibleApiClient

ALLOWED_VERSIONS = {"rv1960", "nvi"}

router = APIRouter(prefix="/topics", tags=["topics"])


@lru_cache(maxsize=1)
def _load_topics() -> dict[str, list[str]]:
    raw = settings.topics_path.read_text(encoding="utf-8")
    data = json.loads(raw)
    return data if isinstance(data, dict) else {}


@router.get("", response_model=list[str])
def list_topics():
    return sorted(_load_topics().keys())


@router.get("/{topic}/verses", response_model=TopicVersesResponse)
async def verses_by_topic(
    topic: str,
    version: str = Query(default=settings.default_version, pattern="^(rv1960|nvi)$"),
    take: int = Query(default=10, ge=1, le=50),
    page: int = Query(default=1, ge=1),
    client: BibleApiClient = Depends(get_bible_client),
):
    version = version.lower()
    if version not in ALLOWED_VERSIONS:
        raise HTTPException(
            status_code=400, detail={"code": "bad_version", "message": "Unsupported version"}
        )

    topics = _load_topics()
    if topic not in topics:
        raise HTTPException(
            status_code=404, detail={"code": "topic_not_found", "message": "Topic not found"}
        )

    queries = topics[topic]

    seen = set()
    verses: list[Verse] = []

    for q in queries:
        payload = await client.search(version=version, q=q, take=take, page=page)
        rows = payload.get("data", []) or []
        for row in rows:
            book = str(row.get("book", ""))
            chapter = int(row.get("chapter", 0) or 0)
            verse_num = int(row.get("number", 0) or 0)
            text = str(row.get("verse", "")).strip()
            ref = f"{book} {chapter}:{verse_num}"

            key = (book, chapter, verse_num, text)
            if key in seen:
                continue
            seen.add(key)

            verses.append(
                Verse(reference=ref, text=text, book=book, chapter=chapter, verse=verse_num)
            )

    return TopicVersesResponse(
        topic=topic,
        version=version,
        queries=queries,
        count=len(verses),
        verses=verses,
    )
