import logging
from pathlib import Path

from x99_bios_tool.logging.setup import setup_logging


def test_logging_writes_utf8_file_and_reuses_handler(tmp_path: Path) -> None:
    logger = setup_logging(tmp_path, "INFO")
    initial_handlers = len(logger.handlers)
    logger.info("测试日志")
    for handler in logger.handlers:
        handler.flush()

    assert setup_logging(tmp_path, "DEBUG") is logger
    assert len(logger.handlers) == initial_handlers
    assert "测试日志" in (tmp_path / "x99-bios-tool.log").read_text(encoding="utf-8")

    for handler in logger.handlers:
        handler.close()
    logger.handlers.clear()
