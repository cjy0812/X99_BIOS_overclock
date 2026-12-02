"""TOML-backed application settings with conservative defaults."""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path

_ALLOWED_SECTIONS = {"app"}
_ALLOWED_APP_KEYS = {"log_level", "window_width", "window_height"}
_ALLOWED_LOG_LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}


@dataclass(frozen=True, slots=True)
class Settings:
    """Validated settings used by the application shell."""

    log_level: str = "INFO"
    window_width: int = 1200
    window_height: int = 800


def load_settings(path: Path) -> Settings:
    """Load TOML settings; a missing file returns safe defaults."""

    if not path.exists():
        return Settings()

    with path.open("rb") as stream:
        raw = tomllib.load(stream)

    unknown_sections = set(raw) - _ALLOWED_SECTIONS
    if unknown_sections:
        raise ValueError(f"Unknown settings section(s): {', '.join(sorted(unknown_sections))}")

    app_values = raw.get("app", {})
    if not isinstance(app_values, dict):
        raise ValueError("The [app] settings section must be a TOML table.")

    unknown_keys = set(app_values) - _ALLOWED_APP_KEYS
    if unknown_keys:
        raise ValueError(f"Unknown [app] setting(s): {', '.join(sorted(unknown_keys))}")

    log_level = app_values.get("log_level", "INFO")
    if not isinstance(log_level, str) or log_level.upper() not in _ALLOWED_LOG_LEVELS:
        raise ValueError("app.log_level must be DEBUG, INFO, WARNING, ERROR, or CRITICAL.")

    width = app_values.get("window_width", 1200)
    height = app_values.get("window_height", 800)
    if type(width) is not int or not 800 <= width <= 7680:
        raise ValueError("app.window_width must be an integer between 800 and 7680.")
    if type(height) is not int or not 600 <= height <= 4320:
        raise ValueError("app.window_height must be an integer between 600 and 4320.")

    return Settings(log_level.upper(), width, height)
