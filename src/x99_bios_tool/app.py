"""Minimal Qt application bootstrap; no BIOS operations are implemented here."""

from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtCore import QStandardPaths
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow

from x99_bios_tool import __version__
from x99_bios_tool.config.settings import load_settings
from x99_bios_tool.logging.setup import setup_logging


def main() -> int:
    """Start the minimal application shell."""

    app = QApplication(sys.argv)
    app.setApplicationName("X99 BIOS Tool")
    app.setApplicationVersion(__version__)
    app.setOrganizationName("X99 BIOS Tool")

    data_location = QStandardPaths.writableLocation(QStandardPaths.AppDataLocation)
    data_dir = Path(data_location) if data_location else Path.home() / ".x99-bios-tool"
    data_dir.mkdir(parents=True, exist_ok=True)

    settings = load_settings(data_dir / "settings.toml")
    logger = setup_logging(data_dir / "logs", settings.log_level)
    logger.info("Application starting; version=%s", __version__)

    window = QMainWindow()
    window.setWindowTitle("X99 BIOS Tool")
    window.resize(settings.window_width, settings.window_height)
    window.setCentralWidget(
        QLabel("工程基础启动成功。BIOS 功能尚未实现；当前版本不会读取或修改固件。")
    )
    window.show()

    result = app.exec()
    logger.info("Application exited; code=%s", result)
    return result
