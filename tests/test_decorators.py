
import logging

from src.timeseries.decorators import (
    count_calls,
    measure_time,
    log_calls,
)


def test_count_calls():
    @count_calls
    def example():
        return 10

    example()
    example()
    example()

    assert example.call_count == 3


def test_measure_time():
    @measure_time
    def example():
        return 10

    result = example()

    assert result == 10


def test_log_calls(caplog):
    @log_calls
    def example():
        return 10

    with caplog.at_level(logging.INFO, logger="timeseries"):
        result = example()

    assert result == 10
    assert "Вызвана функция example" in caplog.text
