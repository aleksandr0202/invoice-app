"""Настройки приложения. Читаются из .env, секреты в коде не хранятся."""
import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

BOT_TOKEN: str = os.getenv("BOT_TOKEN", "").strip()
BOT_USERNAME: str = os.getenv("BOT_USERNAME", "").strip().lstrip("@")
ADMIN_IDS: list[int] = [
    int(x)
    for x in os.getenv("ADMIN_IDS", "").replace(" ", "").split(",")
    if x.strip().lstrip("-").isdigit()
]
SECRET_KEY: str = os.getenv("SECRET_KEY", "change-me-in-env")
WEBAPP_URL: str = os.getenv("WEBAPP_URL", "http://localhost:8000").rstrip("/")
PORT: int = int(os.getenv("PORT", "8000"))
DATABASE_URL: str = os.getenv("DATABASE_URL", f"sqlite:///{BASE_DIR / 'data' / 'app.db'}")
SESSION_TTL_DAYS: int = int(os.getenv("SESSION_TTL_DAYS", "14"))
COOKIE_SECURE: bool = os.getenv("COOKIE_SECURE", "false").lower() in ("1", "true", "yes")
