from pathlib import Path

import pytest

from x99_bios_tool.config.settings import Settings, load_settings


def test_missing_file_returns_safe_defaults(tmp_path: Path) -> None:
    assert load_settings(tmp_path / "missing.toml") == Settings()


def test_valid_toml_is_loaded(tmp_path: Path) -> None:
    path = tmp_path / "settings.toml"
    path.write_text(
        '[app]\nlog_level = "debug"\nwindow_width = 1360\nwindow_height = 900\n',
        encoding="utf-8",
    )
    assert load_settings(path) == Settings("DEBUG", 1360, 900)


def test_unknown_setting_fails_explicitly(tmp_path: Path) -> None:
    path = tmp_path / "settings.toml"
    path.write_text("[app]\nunknown = true\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Unknown"):
        load_settings(path)


@pytest.mark.parametrize(
    "value",
    ['window_width = 400', 'window_height = 500', 'window_width = "wide"'],
)
def test_invalid_window_dimensions_fail(tmp_path: Path, value: str) -> None:
    path = tmp_path / "settings.toml"
    path.write_text(f"[app]\n{value}\n", encoding="utf-8")
    with pytest.raises(ValueError):
        load_settings(path)
