"""Интеграционные тесты CLI и журнала."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from src.financecli.cli import main
from src.financecli.logger import setup_logging


class CLITests(unittest.TestCase):
    """Проверить запись файла, коды завершения и логирование."""

    def setUp(self):
        """Создать временный каталог для результатов."""
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.output = self.directory / 'output.json'

    def run_cli(self, input_path='data/input.json', mode='process',
                extra=(), output=None):
        """Запустить CLI с тестовыми аргументами."""
        return main([
            '-i', str(input_path), '-o', str(output or self.output),
            '-m', mode, *extra,
        ])

    def test_success(self):
        """Успех возвращает 0 и создаёт корректный JSON."""
        self.assertEqual(self.run_cli(extra=('--category', 'продукты')), 0)
        result = json.loads(self.output.read_text(encoding='utf-8'))
        self.assertEqual(result['summary']['expense'], 3500)

    def test_analyze(self):
        """Фильтр минимальной суммы влияет на расчет."""
        self.assertEqual(self.run_cli(
            mode='analyze', extra=('--min-amount', '2000'),
        ), 0)
        result = json.loads(self.output.read_text(encoding='utf-8'))
        self.assertEqual(result['balance'], 26500)

    def test_stats_csv(self):
        """CSV, даты и verbose работают из CLI."""
        code = self.run_cli(
            'data/transactions.csv', 'stats',
            ('--start', '2026-11-06', '--end', '2026-11-10', '-v'),
        )
        self.assertEqual(code, 0)
        result = json.loads(self.output.read_text(encoding='utf-8'))
        self.assertEqual(result['count'], 2)

    def test_missing(self):
        """Код 1 при отсутствии файла."""
        self.assertEqual(self.run_cli(self.directory / 'missing.json'), 1)

    def test_write_error(self):
        """Код 2 при попытке записать в каталог."""
        self.assertEqual(self.run_cli(output=self.directory), 2)

    def test_broken_json(self):
        """Код 3 при нарушении синтаксиса JSON."""
        broken = self.directory / 'broken.json'
        broken.write_text('{bad}', encoding='utf-8')
        self.assertEqual(self.run_cli(broken), 3)

    def test_empty(self):
        """Пустой JSON обрабатывается без деления на ноль."""
        empty = self.directory / 'empty.json'
        empty.write_text('[]', encoding='utf-8')
        self.assertEqual(self.run_cli(empty, 'stats'), 0)

    def test_reverse_dates(self):
        """Некорректный диапазон дат возвращает 3."""
        self.assertEqual(self.run_cli(extra=(
            '--start', '2026-11-15', '--end', '2026-11-01',
        )), 3)

    def test_invalid_minimum(self):
        """Минимальная сумма должна быть конечной и неотрицательной."""
        self.assertEqual(self.run_cli(extra=('--min-amount', 'nan')), 3)

    def test_help(self):
        """Точка входа выводит справку argparse."""
        result = subprocess.run(
            [sys.executable, 'main.py', '--help'],
            capture_output=True, text=True, check=True,
        )
        self.assertIn('--input', result.stdout)
        self.assertIn('--verbose', result.stdout)

    def test_log_append(self):
        """Файл лога сохраняет предыдущие записи."""
        import logging

        path = self.directory / 'test.log'
        setup_logging(False, path)
        logging.info('first')
        setup_logging(True, path)
        logging.debug('second')
        output = path.read_text(encoding='utf-8')
        self.assertIn('first', output)
        self.assertIn('second', output)
        setup_logging(False)
