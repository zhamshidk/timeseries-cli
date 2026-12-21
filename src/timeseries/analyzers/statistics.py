
"""Функции для статистического анализа временных рядов."""


def calculate_average(data):
    """Вычисляет среднее значение."""

    if not data:
        return 0

    values = [item["value"] for item in data]
    return sum(values) / len(values)


def find_maximum(data):
    """Находит максимальное значение."""

    if not data:
        return None

    return max(item["value"] for item in data)


def find_minimum(data):
    """Находит минимальное значение."""

    if not data:
        return None

    return min(item["value"] for item in data)


def determine_trend(data):
    """Определяет общий тренд временного ряда."""

    if len(data) < 2:
        return "недостаточно данных"

    first_value = data[0]["value"]
    last_value = data[-1]["value"]

    if last_value > first_value:
        return "рост"
    elif last_value < first_value:
        return "снижение"
    else:
        return "без изменений"


def group_by_month(data):
    """Группирует записи по месяцам."""

    result = {}

    for item in data:
        month = item["date"][:7]

        if month not in result:
            result[month] = []

        result[month].append(item)

    return result
