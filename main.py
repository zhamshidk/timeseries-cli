"""Главный модуль командной строки."""

from datetime import date
import argparse
import json
import sys
import math
from pathlib import Path

from src.timeseries.analyzers import (
    TimeSeries,
    calculate_average,
    find_maximum,
    find_minimum,
    determine_trend,
    group_by_month,
)
from src.timeseries.factories import (
    create_date_range_filter,
    create_value_threshold_filter,
    create_moving_average,
    create_pipeline,
)
from src.timeseries.logger import setup_logger


def main():
    parser = argparse.ArgumentParser(
        description="Обработчик временных рядов"
    )

    parser.add_argument(
        "-i", "--input",
        required=True,
        help="Путь к входному JSON или CSV файлу"
    )

    parser.add_argument(
        "-o", "--output",
        default="output.json",
        help="Путь для сохранения результата"
    )

    parser.add_argument(
        "-m", "--mode",
        choices=["stats", "process"],
        default="stats",
        help="Режим работы программы"
    )

    parser.add_argument(
        "--start",
        help="Начальная дата фильтрации"
    )

    parser.add_argument(
        "--end",
        help="Конечная дата фильтрации"
    )

    parser.add_argument(
        "--min-value",
        type=float,
        help="Минимальное значение"
    )

    parser.add_argument(
        "--window",
        type=int,
        default=3,
        help="Размер окна скользящего среднего"
    )

    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Включить подробный вывод"
    )

    args = parser.parse_args()

    if args.min_value is not None and not math.isfinite(args.min_value):
        parser.error("--min-value должен быть конечным числом")

    if args.window <= 0:
        parser.error("--window должен быть положительным числом")

    if bool(args.start) != bool(args.end):
        parser.error("--start и --end нужно указывать вместе")

    if args.start and args.end:
        try:
            start_date = date.fromisoformat(args.start)
            end_date = date.fromisoformat(args.end)

            if start_date > end_date:
                parser.error("--start не может быть позже --end")

        except ValueError:
            parser.error("Даты должны иметь формат ГГГГ-ММ-ДД")

    logger = setup_logger(args.verbose)

    input_path = Path(args.input)
    output_path = Path(args.output)

    if not input_path.is_file():
        logger.error("Входной файл не найден: %s", input_path)
        return 2

    try:
        if input_path.suffix.lower() == ".json":
            series = TimeSeries.from_json(input_path)
        elif input_path.suffix.lower() == ".csv":
            series = TimeSeries.from_csv(input_path)
        else:
            logger.error("Неподдерживаемый формат файла")
            return 2

        logger.info("Загружено записей: %s", len(series))

        data = series()

        if args.mode == "stats":
            print("Количество записей:", len(data))
            print("Среднее:", calculate_average(data))
            print("Максимум:", find_maximum(data))
            print("Минимум:", find_minimum(data))
            print("Тренд:", determine_trend(data))

            print("\nГруппировка по месяцам:")
            for month, records in group_by_month(data).items():
                print(month, "-", len(records), "записей")

        elif args.mode == "process":
            transforms = []

            if args.start and args.end:
                transforms.append(
                    create_date_range_filter(args.start, args.end)
                )

            if args.min_value is not None:
                transforms.append(
                    create_value_threshold_filter(args.min_value)
                )

            transforms.append(create_moving_average(args.window))

            pipeline = create_pipeline(transforms)
            data = pipeline(data)

            with output_path.open("w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)

            logger.info("Результат сохранён: %s", output_path)
            print("Обработано записей:", len(data))
            print("Результат сохранён в:", output_path)

        return 0

    except (ValueError, KeyError, OSError, json.JSONDecodeError) as error:
        logger.error("Ошибка обработки: %s", error)
        return 1


if __name__ == "__main__":
    sys.exit(main())
