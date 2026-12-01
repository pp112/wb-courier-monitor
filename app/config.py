import json
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).parent.parent
TARGETS_FILE = BASE_DIR / "data" / "targets.txt"
AUTH_FILE = BASE_DIR / "data" / "auth.json"
PROXY_FLAG = BASE_DIR / "data" / "proxy.on"

TELEGRAM_BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
TELEGRAM_CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]


POLL_INTERVAL = int(os.environ.get("POLL_INTERVAL", "60"))


def load_targets() -> list[str]:
    if not TARGETS_FILE.exists():
        return []
    lines = TARGETS_FILE.read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip()]


def load_auth() -> dict | None:
    if AUTH_FILE.exists():
        return json.loads(AUTH_FILE.read_text(encoding="utf-8"))
    return None
