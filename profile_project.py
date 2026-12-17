"""Профилирование и сравнение оптимизированного конвейера."""
import cProfile
import pstats
import timeit

from src.financecli import FinanceTracker, Pipeline
from src.financecli.analyzers import summarize_rows
from src.financecli.factories import (
    create_amount_filter,
    create_category_filter,
)


def main():
    """Выполнить измерения на одинаковом наборе из 5000 транзакций."""
    tracker = FinanceTracker(
        list(FinanceTracker.from_json('data/input.json')) * 1000
    )
    pipeline = Pipeline()
    rows = list(tracker)
    print(f'Набор данных: {len(tracker)} транзакций')
    print('\n=== cProfile: топ-5 по собственному времени ===')
    profiler = cProfile.Profile()
    profiler.runcall(pipeline.process, tracker, 'analyze')
    pstats.Stats(profiler).strip_dirs().sort_stats('tottime').print_stats(5)

    print('=== timeit: 1000 вызовов каждого фильтра ===')
    for name, function in [
        ('category_filter', create_category_filter('продукты')),
        ('amount_filter', create_amount_filter(2000)),
    ]:
        elapsed = timeit.timeit(lambda: function(rows), number=1000)
        print(f'{name}: {elapsed:.6f} с, {elapsed:.6f} мс/вызов')

    print('\n=== Сравнение режимов (ядро, среднее из 10) ===')
    for mode in ('process', 'analyze', 'stats'):
        elapsed = timeit.timeit(
            lambda: pipeline.process(tracker, mode), number=10
        )
        print(f'{mode}: {elapsed / 10:.6f} с')

    print('\n=== Оптимизация: устранение повторной валидации ===')
    def baseline():
        return FinanceTracker(rows).summary()

    def optimized():
        return summarize_rows(rows)

    assert baseline() == optimized()
    before = min(timeit.repeat(baseline, number=20, repeat=3)) / 20
    after = min(timeit.repeat(optimized, number=20, repeat=3)) / 20
    print(f'До: {before:.6f} с')
    print(f'После: {after:.6f} с')
    print(f'Отношение времени до/после: {before / after:.2f}x')
    print('Итоги обеих реализаций совпадают.')


if __name__ == '__main__':
    main()
