
import json

from src.timeseries.analyzers import TimeSeries


def test_load_from_json(tmp_path):
    data = [
        {"date": "2026-12-01", "value": 20.5},
        {"date": "2026-12-02", "value": 22.0},
    ]

    file_path = tmp_path / "test_data.json"

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(data, file)

    series = TimeSeries.from_json(file_path)

    assert len(series) == 2
    assert series[0]["value"] == 20.5


def test_load_from_csv(tmp_path):
    file_path = tmp_path / "test_data.csv"

    file_path.write_text(
        "date,value\n"
        "2026-12-01,20.5\n"
        "2026-12-02,22.0\n",
        encoding="utf-8"
    )

    series = TimeSeries.from_csv(file_path)

    assert len(series) == 2
    assert series[0]["date"] == "2026-12-01"
    assert series[1]["value"] == 22.0
