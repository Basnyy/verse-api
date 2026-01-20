from fastapi import Request

from app.services.bible_api import BibleApiClient


def get_bible_client(request: Request) -> BibleApiClient:
    return request.app.state.bible_client
