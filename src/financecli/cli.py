"""Интерфейс командной строки."""
import argparse
import csv
import json
import logging
import math
from datetime import date
from pathlib import Path

from . import FinanceTracker, Pipeline
from .factories import (
    create_amount_filter,
    create_category_filter,
    create_date_range_filter,
)
from .logger import setup_logging


def build_parser():
    """Создать парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(description='Трекер личных финансов')
    parser.add_argument('-i', '--input', required=True, type=Path,
                        help='Входной файл JSON или CSV')
    parser.add_argument('-o', '--output', required=True, type=Path,
                        help='Выходной JSON')
    parser.add_argument('-m', '--mode', required=True,
                        choices=['process', 'analyze', 'stats'],
                        help='Режим обработки')
    parser.add_argument('-v', '--verbose', action='store_true',
                        help='Подробный вывод DEBUG')
    parser.add_argument('--category', help='Категория транзакций')
    parser.add_argument('--min-amount', type=float,
                        help='Минимальная сумма')
    parser.add_argument('--start', type=date.fromisoformat,
                        help='Начальная дата YYYY-MM-DD')
    parser.add_argument('--end', type=date.fromisoformat,
                        help='Конечная дата YYYY-MM-DD')
    return parser


def main(argv=None):
    """Выполнить обработку аргументов и вернуть код завершения."""
    args = build_parser().parse_args(argv)
    try:
        setup_logging(args.verbose)
    except OSError as exc:
        logging.basicConfig(level=logging.ERROR)
        logging.error('Ошибка открытия журнала: %s', exc)
        return 2

    logging.info('Запуск: %s', args.mode)
    try:
        if not args.input.is_file():
            raise FileNotFoundError(args.input)
        suffix = args.input.suffix.lower()
        if suffix == '.csv':
            tracker = FinanceTracker.from_csv(args.input)
        elif suffix == '.json':
            tracker = FinanceTracker.from_json(args.input)
        else:
            raise ValueError('Поддерживаются только JSON и CSV')

        filters = []
        if args.category is not None:
            filters.append(create_category_filter(args.category))
        if args.min_amount is not None:
            if not math.isfinite(args.min_amount) or args.min_amount < 0:
                raise ValueError('Некорректный минимум суммы')
            filters.append(create_amount_filter(args.min_amount))
        if args.start or args.end:
            start = args.start or date.min
            end = args.end or date.max
            if start > end:
                raise ValueError('Начало позже конца')
            filters.append(create_date_range_filter(
                start.isoformat(), end.isoformat()
            ))
        if not tracker:
            logging.warning('Пустой список транзакций')
        result = Pipeline(filters).process(tracker, args.mode)
        if not result.get('count', result.get('summary', {}).get('count')):
            logging.warning('Нет транзакций для результата')
    except OSError as exc:
        logging.error('Ошибка чтения: %s', exc)
        return 1
    except (ValueError, TypeError, csv.Error) as exc:
        logging.error('Некорректные данные: %s', exc)
        return 3

    try:
        args.output.write_text(
            json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False)
            + '\n',
            encoding='utf-8',
        )
    except OSError as exc:
        logging.error('Ошибка сохранения: %s', exc)
        return 2
    except ValueError as exc:
        logging.error('Некорректный результат: %s', exc)
        return 3
    logging.info('Результат сохранён: %s', args.output)
    return 0
