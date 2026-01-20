from __future__ import annotations

from typing import Any

import httpx

from app.core.settings import settings


class BibleApiClient:
    def __init__(self) -> None:
        self._client: httpx.AsyncClient | None = None

    async def start(self) -> None:
        if self._client is None:
            self._client = httpx.AsyncClient(base_url=settings.upstream_base_url, timeout=10.0)

    async def close(self) -> None:
        if self._client is not None:
            await self._client.aclose()
            self._client = None

    async def search(self, version: str, q: str, take: int = 10, page: int = 1) -> dict[str, Any]:
        if self._client is None:
            raise RuntimeError("BibleApiClient not started")

        url = f"/api/read/{version}/search"
        params = {"q": q, "take": take, "page": page}
        r = await self._client.get(url, params=params)
        r.raise_for_status()
        return r.json()
