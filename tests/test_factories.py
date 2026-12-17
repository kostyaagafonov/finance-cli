"""Проверки независимых фабрик и замыкания конвейера."""
import unittest

from src.financecli import FinanceTracker
from src.financecli.factories import (
    create_amount_filter,
    create_category_filter,
    create_date_range_filter,
    create_pipeline,
)


class FactoryTests(unittest.TestCase):
    """Проверить отбор записей и граничные значения."""

    def setUp(self):
        """Загрузить демонстрационные транзакции."""
        self.rows = list(FinanceTracker.from_json('data/input.json'))

    def test_category(self):
        """Категория выбирает одну подходящую запись."""
        result = create_category_filter('продукты')(self.rows)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['amount'], 3500)

    def test_amount_boundary(self):
        """Минимальная сумма включается в выборку."""
        self.assertEqual(len(create_amount_filter(3500)(self.rows)), 4)

    def test_date_boundaries(self):
        """Обе границы диапазона включаются."""
        result = create_date_range_filter(
            '2026-11-06', '2026-11-10'
        )(self.rows)
        self.assertEqual(len(result), 2)

    def test_no_match(self):
        """Несуществующая категория даёт пустой результат."""
        self.assertEqual(create_category_filter('нет')(self.rows), [])

    def test_empty(self):
        """Пустой список не вызывает ошибок."""
        self.assertEqual(create_amount_filter(0)([]), [])

    def test_combined(self):
        """Фильтры применяются последовательно."""
        apply = create_pipeline([
            create_category_filter('продукты'),
            create_amount_filter(4000),
        ])
        self.assertEqual(apply(self.rows), [])
        self.assertEqual(len(self.rows), 5)

    def test_independent_closures(self):
        """Разные фабрики сохраняют собственные параметры."""
        first = create_category_filter('продукты')
        second = create_category_filter('аренда')
        self.assertNotEqual(first(self.rows), second(self.rows))
