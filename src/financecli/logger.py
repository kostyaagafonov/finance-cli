"""Настройка журнала событий."""
import logging
from pathlib import Path


def setup_logging(verbose=False, log_path=None):
    """Подключить консольный и файловый обработчики."""
    path = (Path(log_path) if log_path is not None else
            Path(__file__).resolve().parents[2] / 'data' / 'app.log')
    path.parent.mkdir(parents=True, exist_ok=True)
    file_handler = logging.FileHandler(path, mode='a', encoding='utf-8')
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format='[%(asctime)s] [%(levelname)s] %(message)s',
        handlers=[logging.StreamHandler(), file_handler],
        force=True,
    )
