
from src.timeseries.analyzers import (
    calculate_average,
    find_maximum,
    find_minimum,
    determine_trend,
    group_by_month,
)


def test_calculate_average():
    data = [
        {"date": "2026-12-01", "value": 10},
        {"date": "2026-12-02", "value": 20},
        {"date": "2026-12-03", "value": 30},
    ]

    assert calculate_average(data) == 20


def test_find_maximum():
    data = [
        {"date": "2026-12-01", "value": 10},
        {"date": "2026-12-02", "value": 30},
        {"date": "2026-12-03", "value": 20},
    ]

    assert find_maximum(data) == 30


def test_find_minimum():
    data = [
        {"date": "2026-12-01", "value": 10},
        {"date": "2026-12-02", "value": 30},
        {"date": "2026-12-03", "value": 20},
    ]

    assert find_minimum(data) == 10


def test_determine_trend_growth():
    data = [
        {"date": "2026-12-01", "value": 10},
        {"date": "2026-12-02", "value": 20},
    ]

    assert determine_trend(data) == "рост"


def test_determine_trend_decline():
    data = [
        {"date": "2026-12-01", "value": 20},
        {"date": "2026-12-02", "value": 10},
    ]

    assert determine_trend(data) == "снижение"


def test_determine_trend_stable():
    data = [
        {"date": "2026-12-01", "value": 10},
        {"date": "2026-12-02", "value": 10},
    ]

    assert determine_trend(data) == "без изменений"


def test_determine_trend_not_enough_data():
    assert determine_trend([]) == "недостаточно данных"


def test_group_by_month():
    data = [
        {"date": "2026-12-01", "value": 10},
        {"date": "2026-12-15", "value": 20},
        {"date": "2027-01-01", "value": 30},
    ]

    result = group_by_month(data)

    assert len(result["2026-12"]) == 2
    assert len(result["2027-01"]) == 1


def test_empty_data():
    assert calculate_average([]) == 0
    assert find_maximum([]) is None
    assert find_minimum([]) is None
    assert group_by_month([]) == {}
