"""Модуль конфигурации логгера."""
import logging
import os
from typing import Optional


def setup_logger(name: str, log_file: str, level: int = logging.DEBUG) -> logging.Logger:
    """
    Настройка логгера для модуля.

    Args:
        name: Имя логгера (обычно __name__ модуля)
        log_file: Имя файла для записи логов
        level: Уровень логирования

    Returns:
        Настроенный объект логгера
    """
    # Создаем папку logs если она не существует
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    # Полный путь к файлу лога
    log_path = os.path.join(log_dir, log_file)

    # Создаем логгер
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Очищаем существующие handlers чтобы избежать дублирования
    if logger.handlers:
        logger.handlers.clear()

    # Создаем file handler который перезаписывает файл при каждом запуске
    file_handler = logging.FileHandler(log_path, mode='w', encoding='utf-8')
    file_handler.setLevel(level)

    # Создаем форматтер
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(formatter)

    # Добавляем handler к логгеру
    logger.addHandler(file_handler)

    # Предотвращаем передачу логов родительским логгерам
    logger.propagate = False

    return logger


def get_masks_logger() -> logging.Logger:
    """Получить логгер для модуля masks."""
    return setup_logger('masks', 'masks.log')


def get_utils_logger() -> logging.Logger:
    """Получить логгер для модуля utils."""
    return setup_logger('utils', 'utils.log')