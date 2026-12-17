"""Публичный интерфейс Finance CLI."""
from .analyzers import FinanceTracker
from .pipeline import Pipeline

__version__ = '1.0.0'
__all__ = ['FinanceTracker', 'Pipeline', '__version__']
