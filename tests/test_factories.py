
import pytest

from src.timeseries.factories import (
    create_date_range_filter,
    create_value_threshold_filter,
    create_moving_average,
    create_pipeline,
)


@pytest.fixture
def sample_data():
    return [
        {"date": "2026-12-01", "value": 20.0},
        {"date": "2026-12-02", "value": 22.0},
        {"date": "2026-12-03", "value": 24.0},
        {"date": "2026-12-04", "value": 26.0},
    ]


def test_date_range_filter(sample_data):
    filter_func = create_date_range_filter(
        "2026-12-02", "2026-12-03"
    )

    result = filter_func(sample_data)

    assert len(result) == 2
    assert result[0]["date"] == "2026-12-02"


def test_value_threshold_filter(sample_data):
    filter_func = create_value_threshold_filter(23)

    result = filter_func(sample_data)

    assert len(result) == 2
    assert result[0]["value"] == 24.0


def test_moving_average(sample_data):
    moving_average = create_moving_average(2)

    result = moving_average(sample_data)

    assert result[0]["value"] == 20.0
    assert result[1]["value"] == 21.0
    assert result[2]["value"] == 23.0
    assert result[3]["value"] == 25.0


def test_moving_average_invalid_window():
    with pytest.raises(ValueError):
        create_moving_average(0)


def test_pipeline(sample_data):
    pipeline = create_pipeline([
        create_value_threshold_filter(22),
        create_moving_average(2),
    ])

    result = pipeline(sample_data)

    assert len(result) == 3
    assert result[0]["value"] == 22.0
    assert result[1]["value"] == 23.0
