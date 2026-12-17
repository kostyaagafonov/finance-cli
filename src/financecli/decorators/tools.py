"""Декораторы вызовов и времени."""
import logging
from functools import wraps
from time import perf_counter


def log_calls(func):
    """Записывать имя вызываемой функции."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        logging.debug('Вызов %s', func.__name__)
        return func(*args, **kwargs)

    return wrapper


def count_calls(func):
    """Подсчитывать количество вызовов функции."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def measure_time(func):
    """Записывать длительность выполнения функции."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = perf_counter() - start
            logging.debug('%s: %.6f s', func.__name__, elapsed)

    return wrapper
