"""Тесты FinanceTracker, конструкторов и расчётов."""
import unittest

from src.financecli import FinanceTracker


class AnalyzerTests(unittest.TestCase):
    """Проверить загрузку, инкапсуляцию и финансовые итоги."""

    def setUp(self):
        """Загрузить пример из JSON."""
        self.tracker = FinanceTracker.from_json('data/input.json')

    def test_json(self):
        """JSON загружается в объект класса."""
        self.assertIsInstance(self.tracker, FinanceTracker)
        self.assertEqual(len(self.tracker), 5)

    def test_csv(self):
        """CSV и JSON дают одинаковые итоги."""
        csv_tracker = FinanceTracker.from_csv('data/transactions.csv')
        self.assertEqual(csv_tracker(), self.tracker())

    def test_magic(self):
        """Проверить len, str, call, iter и выдачу копий."""
        self.assertEqual(len(self.tracker), 5)
        self.assertIn('5 транзакций', str(self.tracker))
        rows = list(self.tracker)
        rows[0]['amount'] = 0
        self.assertEqual(self.tracker()['income'], 50000)

    def test_totals(self):
        """Суммы и баланс совпадают с ручным расчётом."""
        result = self.tracker()
        self.assertEqual(result['income'], 50000)
        self.assertEqual(result['expense'], 24700)
        self.assertEqual(result['balance'], 25300)
        self.assertEqual(result['average_expense'], 6175)

    def test_categories(self):
        """Расходы группируются по категориям."""
        self.assertEqual(self.tracker()['expenses_by_category'], {
            'аренда': 15000, 'продукты': 3500,
            'транспорт': 1200, 'развлечения': 5000,
        })

    def test_empty(self):
        """При пустом вводе деления на ноль нет."""
        result = FinanceTracker([])()
        self.assertEqual(result['average_expense'], 0)
        self.assertEqual(result['balance'], 0)

    def test_only_income(self):
        """Средняя трата равна нулю при отсутствии расходов."""
        tracker = FinanceTracker([list(self.tracker)[0]])
        self.assertEqual(tracker()['average_expense'], 0)

    def test_missing(self):
        """Отсутствующий входной файл вызывает FileNotFoundError."""
        with self.assertRaises(FileNotFoundError):
            FinanceTracker.from_json('data/no_file.json')

    def test_invalid_transaction(self):
        """Неполная транзакция отклоняется."""
        with self.assertRaises(ValueError):
            FinanceTracker([{}])

    def test_negative_amount(self):
        """Отрицательная сумма отклоняется."""
        row = list(self.tracker)[0]
        row['amount'] = -1
        with self.assertRaises(ValueError):
            FinanceTracker([row])

    def test_invalid_type(self):
        """Неизвестный тип транзакции отклоняется."""
        row = list(self.tracker)[0]
        row['type'] = 'other'
        with self.assertRaises(ValueError):
            FinanceTracker([row])
