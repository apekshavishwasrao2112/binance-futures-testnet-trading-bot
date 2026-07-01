"""Project-wide configuration and environment helpers."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = PROJECT_ROOT / ".env"
LOGS_DIR = PROJECT_ROOT / "logs"
LOG_FILE = LOGS_DIR / "bot.log"


def load_environment() -> None:
    """Load variables from the local .env file if it exists."""
    if ENV_FILE.exists():
        load_dotenv(ENV_FILE, override=False)


def get_env_value(name: str, default: str = "") -> str:
    """Read an environment variable and return a string value."""
    load_environment()
    return os.getenv(name, default).strip()
