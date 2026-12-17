"""Конвейер обработки финансовых транзакций."""
from ..analyzers import summarize_rows
from ..decorators import count_calls, log_calls, measure_time
from ..factories import create_pipeline


class Pipeline:
    """Последовательно применить фильтры и сформировать результат."""

    def __init__(self, filters=()):
        """Сохранить последовательность фильтров."""
        self._filters = tuple(filters)

    def __len__(self):
        """Вернуть количество фильтров."""
        return len(self._filters)

    def __iter__(self):
        """Вернуть итератор по фильтрам."""
        return iter(self._filters)

    @count_calls
    @log_calls
    @measure_time
    def process(self, tracker, mode):
        """Применить фильтры и сформировать результат выбранного режима."""
        rows = create_pipeline(self._filters)(list(tracker))
        summary = summarize_rows(rows)
        if mode == 'process':
            return {'transactions': rows, 'summary': summary}
        if mode == 'analyze':
            return summary
        if mode == 'stats':
            return {
                'count': summary['count'],
                'average_expense': summary['average_expense'],
                'expenses_by_category': summary['expenses_by_category'],
            }
        raise ValueError('Неизвестный режим')
