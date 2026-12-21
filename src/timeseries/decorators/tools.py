
"""Декораторы для контроля выполнения функций."""

import logging
import time
from functools import wraps


def log_calls(func):
    """Записывает информацию о вызове функции."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        logger = logging.getLogger("timeseries")
        logger.info("Вызвана функция %s", func.__name__)

        return func(*args, **kwargs)

    return wrapper


def count_calls(func):
    """Подсчитывает количество вызовов функции."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0

    return wrapper


def measure_time(func):
    """Измеряет время выполнения функции."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()

        result = func(*args, **kwargs)

        elapsed = time.perf_counter() - start_time

        logger = logging.getLogger("timeseries")
        logger.debug(
            "Функция %s выполнена за %.6f сек.",
            func.__name__,
            elapsed
        )

        return result

    return wrapper
