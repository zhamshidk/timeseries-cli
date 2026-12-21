
"""Измерение и сравнение производительности функций проекта."""

import timeit
import cProfile
import pstats

from src.timeseries.analyzers.statistics import calculate_average
from src.timeseries.factories.transformers import create_moving_average


# Создаём большой временной ряд
data = [
    {
        "date": f"2026-12-{(i % 28) + 1:02d}",
        "value": float(i % 100)
    }
    for i in range(10000)
]


def old_moving_average(data, window_size):
    """Старая версия скользящего среднего."""

    result = []

    for i in range(len(data)):
        start = max(0, i - window_size + 1)
        window = data[start:i + 1]

        average = sum(
            item["value"] for item in window
        ) / len(window)

        result.append({
            "date": data[i]["date"],
            "value": round(average, 2)
        })

    return result


def benchmark_average():
    calculate_average(data)


def benchmark_old():
    old_moving_average(data, 30)


def benchmark_new():
    moving_average = create_moving_average(30)
    moving_average(data)


if __name__ == "__main__":
    print("=== Сравнение результатов ===")

    old_result = old_moving_average(data, 30)
    new_result = create_moving_average(30)(data)

    print("Результаты совпадают:", old_result == new_result)

    print("\n=== Сравнение времени выполнения ===")

    old_time = timeit.timeit(benchmark_old, number=100)
    new_time = timeit.timeit(benchmark_new, number=100)

    print(f"Старая версия: {old_time:.4f} сек.")
    print(f"Новая версия: {new_time:.4f} сек.")

    if new_time > 0:
        speedup = old_time / new_time
        print(f"Ускорение: {speedup:.2f} раза")

    print("\n=== Производительность calculate_average ===")

    average_time = timeit.timeit(
        benchmark_average,
        number=100
    )

    print(f"Время выполнения: {average_time:.4f} сек.")

    print("\n=== Профилирование новой версии ===")

    profiler = cProfile.Profile()
    profiler.enable()

    benchmark_new()

    profiler.disable()

    stats = pstats.Stats(profiler)
    stats.sort_stats("cumulative")
    stats.print_stats(5)
