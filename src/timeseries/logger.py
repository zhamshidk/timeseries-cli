
"""Настройка системы логирования проекта."""

import logging
from pathlib import Path


def setup_logger(verbose=False):
    """Настраивает вывод логов в консоль и файл."""

    logger = logging.getLogger("timeseries")
    logger.setLevel(logging.DEBUG)

    # Удаляем старые обработчики
    logger.handlers.clear()

    # Формат сообщений
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    # Запись в файл
    log_file = Path("timeseries.log")

    file_handler = logging.FileHandler(
        log_file,
        encoding="utf-8"
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    # Вывод в консоль
    console_handler = logging.StreamHandler()
    console_handler.setLevel(
        logging.DEBUG if verbose else logging.INFO
    )
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
