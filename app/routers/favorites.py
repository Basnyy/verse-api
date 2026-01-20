from __future__ import annotations

from datetime import datetime
from fastapi import APIRouter, HTTPException

from app.config import ALLOWED_VERSIONS
from app.repos.favorites_repo import FavoritesRepo
from app.schemas import Favorite, FavoriteCreate

router = APIRouter(prefix="/favorites", tags=["favorites"])
repo = FavoritesRepo()


@router.get("", response_model=list[Favorite])
def list_favorites():
    items = repo.list_all()
    parsed = []
    for x in items:
        x = dict(x)
        x["created_at"] = datetime.fromisoformat(x["created_at"])
        parsed.append(x)
    return parsed


@router.post("", response_model=Favorite, status_code=201)
def add_favorite(body: FavoriteCreate):
    version = body.version.lower()
    if version not in ALLOWED_VERSIONS:
        raise HTTPException(status_code=400, detail="Unsupported version")

    item = repo.add(
        {
            "topic": body.topic,
            "version": version,
            "reference": body.reference,
            "text": body.text,
        }
    )
    item["created_at"] = datetime.fromisoformat(item["created_at"])
    return item


@router.delete("/{fav_id}", status_code=204)
def delete_favorite(fav_id: str):
    ok = repo.delete(fav_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Favorite not found")
    return None
