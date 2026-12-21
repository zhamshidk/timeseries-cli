
"""Класс для хранения и анализа временных рядов."""

import json
import csv
from pathlib import Path
from datetime import date


class TimeSeries:
    """Хранит и предоставляет доступ к данным временного ряда."""

    def __init__(self, data: list[dict]):
        """Создаёт временной ряд из списка записей."""

        self._data = []

        for item in data:
            if "date" not in item or "value" not in item:
                raise ValueError("Каждая запись должна содержать date и value")

            date.fromisoformat(item["date"])

            if not isinstance(item["value"], (int, float)):
                raise ValueError("Значение должно быть числом")

            self._data.append({
                "date": item["date"],
                "value": float(item["value"])
            })

        self._data.sort(key=lambda item: item["date"])

    @classmethod
    def from_json(cls, path: str | Path):
        """Создаёт временной ряд из JSON-файла."""

        path = Path(path)

        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        return cls(data)

    @classmethod
    def from_csv(cls, path: str | Path):
        """Создаёт временной ряд из CSV-файла."""

        path = Path(path)

        with path.open("r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            data = [
                {
                    "date": row["date"],
                    "value": float(row["value"])
                }
                for row in reader
            ]

        return cls(data)

    def __len__(self):
        """Возвращает количество записей."""

        return len(self._data)

    def __str__(self):
        """Возвращает краткое описание временного ряда."""

        return f"TimeSeries: {len(self)} записей"

    def __getitem__(self, index):
        """Позволяет получать записи по индексу."""

        return self._data[index]

    def __iter__(self):
        """Позволяет перебирать записи."""

        return iter(self._data)

    def __call__(self, min_value=None):
        """Возвращает все записи или записи выше порога."""

        if min_value is None:
            return self._data.copy()

        return [
            item for item in self._data
            if item["value"] >= min_value
        ]
