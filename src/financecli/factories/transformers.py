"""Фабрики замыканий для фильтрации транзакций."""
import logging


def create_category_filter(category):
    """Создать фильтр по категории."""
    def category_filter(rows):
        result = [row for row in rows if row['category'] == category]
        logging.debug('Фильтр категории: осталось %d', len(result))
        return result

    return category_filter


def create_amount_filter(min_amount):
    """Создать фильтр по минимальной сумме."""
    def amount_filter(rows):
        result = [row for row in rows if row['amount'] >= min_amount]
        logging.debug('Фильтр суммы: осталось %d', len(result))
        return result

    return amount_filter


def create_date_range_filter(start, end):
    """Создать фильтр по включительным границам дат."""
    def date_range_filter(rows):
        result = [row for row in rows if start <= row['date'] <= end]
        logging.debug('Фильтр дат: осталось %d', len(result))
        return result

    return date_range_filter


def create_pipeline(filters):
    """Создать функцию последовательного применения фильтров."""
    steps = tuple(filters)

    def apply(rows):
        for step in steps:
            rows = step(rows)
        return rows

    return apply
