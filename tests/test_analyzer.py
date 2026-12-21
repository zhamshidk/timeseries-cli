
import pytest

from src.timeseries.analyzers import TimeSeries


@pytest.fixture
def sample_data():
    return [
        {"date": "2026-12-03", "value": 19.8},
        {"date": "2026-12-01", "value": 20.5},
        {"date": "2026-12-02", "value": 22.0},
    ]


def test_create_timeseries(sample_data):
    series = TimeSeries(sample_data)

    assert len(series) == 3


def test_string_representation(sample_data):
    series = TimeSeries(sample_data)

    assert str(series) == "TimeSeries: 3 записей"


def test_getitem(sample_data):
    series = TimeSeries(sample_data)

    assert series[0]["date"] == "2026-12-01"


def test_call_without_filter(sample_data):
    series = TimeSeries(sample_data)

    assert len(series()) == 3


def test_call_with_filter(sample_data):
    series = TimeSeries(sample_data)

    result = series(min_value=21)

    assert len(result) == 1
    assert result[0]["value"] == 22.0


def test_iteration(sample_data):
    series = TimeSeries(sample_data)

    assert len(list(series)) == 3


def test_invalid_date():
    with pytest.raises(ValueError):
        TimeSeries([{"date": "не дата", "value": 10}])


def test_missing_field():
    with pytest.raises(ValueError):
        TimeSeries([{"date": "2026-12-01"}])


def test_invalid_value():
    with pytest.raises(ValueError):
        TimeSeries([{"date": "2026-12-01", "value": "текст"}])


def test_empty_timeseries():
    series = TimeSeries([])

    assert len(series) == 0
