from __future__ import annotations

import json
import os
import tempfile
from datetime import datetime, timezone
from threading import Lock
from typing import Any
from uuid import uuid4

from app.config import FAVORITES_FILE


class FavoritesRepo:
    def __init__(self) -> None:
        self._lock = Lock()
        FAVORITES_FILE.parent.mkdir(parents=True, exist_ok=True)
        if not FAVORITES_FILE.exists():
            FAVORITES_FILE.write_text("[]", encoding="utf-8")

    def list_all(self) -> list[dict[str, Any]]:
        with self._lock:
            return self._read()

    def add(self, payload: dict[str, Any]) -> dict[str, Any]:
        item = {
            "id": str(uuid4()),
            "created_at": datetime.now(timezone.utc).isoformat(),
            **payload,
        }
        with self._lock:
            data = self._read()
            data.append(item)
            self._write_atomic(data)
        return item

    def delete(self, fav_id: str) -> bool:
        with self._lock:
            data = self._read()
            new_data = [x for x in data if x.get("id") != fav_id]
            if len(new_data) == len(data):
                return False
            self._write_atomic(new_data)
            return True

    def _read(self) -> list[dict[str, Any]]:
        raw = FAVORITES_FILE.read_text(encoding="utf-8")
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            data = []
        return data if isinstance(data, list) else []

    def _write_atomic(self, data: list[dict[str, Any]]) -> None:
        content = json.dumps(data, ensure_ascii=False, indent=2)
        fd, tmp_path = tempfile.mkstemp(dir=str(FAVORITES_FILE.parent), prefix="favorites_", suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                f.write(content)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp_path, FAVORITES_FILE)
        finally:
            try:
                if os.path.exists(tmp_path):
                    os.remove(tmp_path)
            except OSError:
                pass
