from __future__ import annotations

import json
from fastapi import APIRouter, HTTPException, Query

from app.config import ALLOWED_VERSIONS, DEFAULT_VERSION, TOPICS_FILE
from app.schemas import TopicVersesResponse, Verse
from app.services.bible_api import BibleApiClient

router = APIRouter(prefix="/topics", tags=["topics"])


def _load_topics() -> dict[str, list[str]]:
    raw = TOPICS_FILE.read_text(encoding="utf-8")
    data = json.loads(raw)
    return data if isinstance(data, dict) else {}


@router.get("", response_model=list[str])
def list_topics():
    topics = _load_topics()
    return sorted(topics.keys())


@router.get("/{topic}/verses", response_model=TopicVersesResponse)
async def verses_by_topic(
    topic: str,
    version: str = Query(default=DEFAULT_VERSION, pattern="^(rv1960|nvi)$"),
    take: int = Query(default=10, ge=1, le=50),
    page: int = Query(default=1, ge=1),
):
    version = version.lower()
    if version not in ALLOWED_VERSIONS:
        raise HTTPException(status_code=400, detail="Unsupported version")

    topics = _load_topics()
    if topic not in topics:
        raise HTTPException(status_code=404, detail="Topic not found")

    queries = topics[topic]
    client: BibleApiClient = router.bible_client  # type: ignore[attr-defined]

    seen = set()
    out: list[Verse] = []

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
            out.append(
                Verse(
                    reference=ref,
                    text=text,
                    book=book,
                    chapter=chapter,
                    verse=verse_num,
                )
            )

    return TopicVersesResponse(
        topic=topic,
        version=version,
        queries=queries,
        count=len(out),
        verses=out,
    )
