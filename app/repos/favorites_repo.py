from __future__ import annotations

import json
import os
import tempfile
from datetime import UTC, datetime
from typing import Any
from uuid import uuid4

import portalocker

from app.core.settings import settings


class FavoritesRepo:
    def __init__(self) -> None:
        self._path = settings.favorites_path
        self._path.parent.mkdir(parents=True, exist_ok=True)
        if not self._path.exists():
            self._path.write_text("[]", encoding="utf-8")

        self._lock_path = str(self._path) + ".lock"

    def list_all(self) -> list[dict[str, Any]]:
        with portalocker.Lock(self._lock_path, timeout=3):
            return self._read()

    def add(self, payload: dict[str, Any]) -> dict[str, Any]:
        item = {
            "id": str(uuid4()),
            "created_at": datetime.now(UTC).isoformat(),
            **payload,
        }
        with portalocker.Lock(self._lock_path, timeout=3):
            data = self._read()
            data.append(item)
            self._write_atomic(data)
        return item

    def delete(self, fav_id: str) -> bool:
        with portalocker.Lock(self._lock_path, timeout=3):
            data = self._read()
            new_data = [x for x in data if x.get("id") != fav_id]
            if len(new_data) == len(data):
                return False
            self._write_atomic(new_data)
            return True

    def _read(self) -> list[dict[str, Any]]:
        raw = self._path.read_text(encoding="utf-8")
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            data = []
        return data if isinstance(data, list) else []

    def _write_atomic(self, data: list[dict[str, Any]]) -> None:
        content = json.dumps(data, ensure_ascii=False, indent=2)

        fd, tmp_path = tempfile.mkstemp(
            dir=str(self._path.parent), prefix="favorites_", suffix=".tmp"
        )
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write(content)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp_path, self._path)
        finally:
            try:
                if os.path.exists(tmp_path):
                    os.remove(tmp_path)
            except OSError:
                pass
