"""Модуль для обработки банковских операций."""
import logging
import re
from collections import Counter
from typing import Dict, List, Any, Pattern

from src.logging_config.logger_config import get_utils_logger

# Инициализация логгера
logger: logging.Logger = get_utils_logger()


def search_operations_by_description(data: List[Dict[str, Any]], search: str) -> List[Dict[str, Any]]:
    """
    Ищет операции по строке в описании с использованием регулярных выражений.

    Args:
        data: Список словарей с данными о банковских операциях
        search: Строка для поиска в описании операций

    Returns:
        Список словарей с операциями, у которых в описании есть искомая строка
    """
    try:
        logger.debug(f"Поиск операций по строке: '{search}'")

        if not data:
            logger.warning("Передан пустой список операций для поиска")
            return []

        if not search.strip():
            logger.warning("Передана пустая строка для поиска")
            return data

        # Создаем регулярное выражение для поиска (игнорируем регистр)
        pattern: Pattern = re.compile(re.escape(search), re.IGNORECASE)
        matched_operations: List[Dict[str, Any]] = []

        for operation in data:
            description = operation.get('description', '')
            if description and pattern.search(description):
                matched_operations.append(operation)

        logger.info(f"Найдено {len(matched_operations)} операций по запросу '{search}'")
        return matched_operations

    except re.error as e:
        error_msg = f"Ошибка в регулярном выражении для поиска '{search}': {str(e)}"
        logger.error(error_msg)
        raise ValueError(error_msg)

    except Exception as e:
        error_msg = f"Ошибка при поиске операций: {str(e)}"
        logger.exception(error_msg)
        raise


def count_operations_by_category(data: List[Dict[str, Any]], categories: List[str]) -> Dict[str, int]:
    """
    Подсчитывает количество операций по категориям.

    Args:
        data: Список словарей с данными о банковских операциях
        categories: Список категорий для подсчета

    Returns:
        Словарь с количеством операций по каждой категории
    """
    try:
        logger.debug(f"Подсчет операций по категориям: {categories}")

        if not data:
            logger.warning("Передан пустой список операций для подсчета")
            return {category: 0 for category in categories}

        # Приводим категории к нижнему регистру для сравнения
        normalized_categories = [cat.lower() for cat in categories]

        # Собираем все описания операций
        descriptions = []
        for operation in data:
            description = operation.get('description', '')
            if description:
                descriptions.append(description.lower())

        # Используем Counter для подсчета
        description_counter = Counter(descriptions)

        # Формируем результат только для запрошенных категорий
        result: Dict[str, int] = {}
        for category in categories:
            count = description_counter.get(category.lower(), 0)
            result[category] = count

        logger.info(f"Подсчет завершен: {result}")
        return result

    except Exception as e:
        error_msg = f"Ошибка при подсчете операций по категориям: {str(e)}"
        logger.exception(error_msg)
        raise


def filter_operations_by_status(data: List[Dict[str, Any]], status: str) -> List[Dict[str, Any]]:
    """
    Фильтрует операции по статусу (регистронезависимо).

    Args:
        data: Список операций
        status: Статус для фильтрации

    Returns:
        Отфильтрованный список операций
    """
    try:
        logger.debug(f"Фильтрация операций по статусу: {status}")

        normalized_status = status.lower()
        filtered_operations = [
            op for op in data
            if op.get('state', '').lower() == normalized_status
        ]

        logger.info(f"Отфильтровано операций со статусом '{status}': {len(filtered_operations)}")
        return filtered_operations

    except Exception as e:
        error_msg = f"Ошибка при фильтрации операций по статусу: {str(e)}"
        logger.exception(error_msg)
        raise


def filter_rub_transactions(data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Фильтрует рублевые транзакции.

    Args:
        data: Список операций

    Returns:
        Список рублевых транзакций
    """
    try:
        logger.debug("Фильтрация рублевых транзакций")

        rub_operations = [
            op for op in data
            if op.get('operationAmount', {}).get('currency', {}).get('name', '').lower() in ['rub', 'руб', 'рубль']
        ]

        logger.info(f"Найдено рублевых транзакций: {len(rub_operations)}")
        return rub_operations

    except Exception as e:
        error_msg = f"Ошибка при фильтрации рублевых транзакций: {str(e)}"
        logger.exception(error_msg)
        raise