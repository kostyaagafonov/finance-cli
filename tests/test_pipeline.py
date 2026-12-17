"""Тесты конвейера и декораторов."""
import unittest

from src.financecli import FinanceTracker, Pipeline
from src.financecli.decorators import count_calls, log_calls, measure_time
from src.financecli.factories import create_amount_filter


class PipelineTests(unittest.TestCase):
    """Проверить режимы, итерацию и сохранение метаданных."""

    def setUp(self):
        """Создать тестовые транзакции и фильтр."""
        self.tracker = FinanceTracker.from_json('data/input.json')
        self.pipeline = Pipeline([create_amount_filter(2000)])

    def test_process(self):
        """Режим process включает отфильтрованные записи и итоги."""
        result = self.pipeline.process(self.tracker, 'process')
        self.assertEqual(len(result['transactions']), 4)
        self.assertEqual(result['summary']['count'], 4)

    def test_analyze(self):
        """Режим analyze возвращает финансовые итоги."""
        result = self.pipeline.process(self.tracker, 'analyze')
        self.assertEqual(result['balance'], 26500)

    def test_stats(self):
        """Режим stats возвращает статистику расходов."""
        result = self.pipeline.process(self.tracker, 'stats')
        self.assertEqual(result['count'], 4)
        self.assertEqual(len(result['expenses_by_category']), 3)

    def test_iteration(self):
        """Конвейер доступен для итерации."""
        self.assertEqual(len(self.pipeline), 1)
        self.assertEqual(len(list(self.pipeline)), 1)

    def test_invalid_mode(self):
        """Неверный режим отклоняется."""
        with self.assertRaises(ValueError):
            self.pipeline.process(self.tracker, 'wrong')

    def test_decorators(self):
        """Декораторы сохраняют имя и считают вызовы."""
        @count_calls
        @log_calls
        @measure_time
        def add(a, b):
            return a + b

        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(4, 5), 9)
        self.assertEqual(add.calls, 2)
        self.assertEqual(add.__name__, 'add')
