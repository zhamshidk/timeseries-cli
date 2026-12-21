
"""Фабрики-замыкания для обработки временных рядов."""


def create_date_range_filter(start, end):
    """Создаёт фильтр записей по диапазону дат."""

    def date_filter(data):
        return [
            item for item in data
            if start <= item["date"] <= end
        ]

    return date_filter


def create_value_threshold_filter(min_value):
    """Создаёт фильтр по минимальному значению."""

    def value_filter(data):
        return [
            item for item in data
            if item["value"] >= min_value
        ]

    return value_filter



def create_moving_average(window_size):
    """Создаёт преобразователь скользящего среднего."""

    if window_size <= 0:
        raise ValueError("Размер окна должен быть положительным")

    def moving_average(data):
        result = []
        current_sum = 0

        for i in range(len(data)):
            current_sum += data[i]["value"]

            if i >= window_size:
                current_sum -= data[i - window_size]["value"]

            current_window_size = min(i + 1, window_size)

            average = current_sum / current_window_size

            result.append({
                "date": data[i]["date"],
                "value": round(average, 2)
            })

        return result

    return moving_average


def create_pipeline(transforms):
    """Создаёт последовательность преобразований."""

    def pipeline(data):
        result = data

        for transform in transforms:
            result = transform(result)

        return result

    return pipeline
