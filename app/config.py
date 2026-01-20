from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

TOPICS_FILE = BASE_DIR / "topics.json"
FAVORITES_FILE = BASE_DIR / "data" / "favorites.json"

UPSTREAM_BASE_URL = "https://bible-api.deno.dev"
DEFAULT_VERSION = "rv1960"
ALLOWED_VERSIONS = {"rv1960", "nvi"}
