"""Модель и агрегирование финансовых транзакций."""
import csv
import json
import math
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path


class FinanceTracker:
    """Хранить проверенные транзакции и вычислять итоговые показатели."""

    def __init__(self, rows):
        """Проверить и скопировать список транзакций."""
        if not isinstance(rows, list):
            raise ValueError('Ожидается список транзакций')
        self._rows = []
        for row in rows:
            try:
                amount = Decimal(str(row['amount']))
                if not amount.is_finite() or amount < 0:
                    raise ValueError('Некорректная сумма')
                value = float(amount)
                if not math.isfinite(value):
                    raise ValueError('Слишком большая сумма')
                category = row['category']
                if not isinstance(category, str) or not category.strip():
                    raise ValueError('Некорректная категория')
                kind = row['type']
                if kind not in ('income', 'expense'):
                    raise ValueError('Некорректный тип')
                day = date.fromisoformat(row['date']).isoformat()
                self._rows.append({
                    'amount': value,
                    'category': category,
                    'date': day,
                    'type': kind,
                })
            except (KeyError, TypeError, InvalidOperation) as exc:
                raise ValueError('Некорректная транзакция') from exc

    @classmethod
    def from_json(cls, path):
        """Загрузить транзакции из JSON."""
        return cls(json.loads(Path(path).read_text(encoding='utf-8')))

    @classmethod
    def from_csv(cls, path):
        """Загрузить CSV с обязательными четырьмя колонками."""
        with Path(path).open(encoding='utf-8-sig', newline='') as file:
            reader = csv.DictReader(file, strict=True)
            required = {'amount', 'category', 'date', 'type'}
            if not required.issubset(reader.fieldnames or []):
                raise ValueError('Некорректный заголовок CSV')
            return cls(list(reader))

    def __len__(self):
        """Вернуть число транзакций."""
        return len(self._rows)

    def __str__(self):
        """Вернуть краткое описание объекта."""
        return f'FinanceTracker: {len(self)} транзакций'

    def __iter__(self):
        """Вернуть итератор по копиям транзакций."""
        return (row.copy() for row in self._rows)

    def __call__(self):
        """Рассчитать итоговые показатели."""
        return self.summary()

    def summary(self):
        """Вернуть доходы, расходы, баланс и статистику."""
        return summarize_rows(self._rows)


def summarize_rows(rows):
    """Вычислить все показатели за один проход по проверенным данным."""
    income = expense = Decimal(0)
    categories = {}
    count = expense_count = 0
    for row in rows:
        count += 1
        amount = Decimal(str(row['amount']))
        if row['type'] == 'income':
            income += amount
        else:
            expense += amount
            expense_count += 1
            key = row['category']
            categories[key] = categories.get(key, Decimal(0)) + amount
    return {
        'income': float(income),
        'expense': float(expense),
        'balance': float(income - expense),
        'average_expense': (
            float(expense / expense_count) if expense_count else 0
        ),
        'expenses_by_category': {
            key: float(value) for key, value in categories.items()
        },
        'count': count,
    }
