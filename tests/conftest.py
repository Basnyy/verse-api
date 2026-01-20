import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

tmp_dir = ROOT / ".tmp"
tmp_dir.mkdir(parents=True, exist_ok=True)

test_favs = tmp_dir / "favorites_test.json"
if not test_favs.exists():
    test_favs.write_text("[]", encoding="utf-8")

os.environ.setdefault("APP_FAVORITES_PATH", str(test_favs))
