"""Модуль для загрузки данных из различных форматов файлов."""
import json
import logging
from typing import Any, Dict, List, Optional

import pandas as pd

from src.logging_config.logger_config import get_utils_logger

# Инициализация логгера
logger: logging.Logger = get_utils_logger()


def load_csv_data(file_path: str) -> List[Dict[str, Any]]:
    """
    Загружает данные операций из CSV файла.

    Args:
        file_path: Путь к CSV файлу

    Returns:
        Список словарей с транзакциями

    Raises:
        FileNotFoundError: Если файл не найден
        ValueError: Если ошибка обработки данных
    """
    try:
        logger.debug(f"Попытка загрузки данных из CSV файла: {file_path}")

        # Читаем CSV файл с помощью pandas
        df: pd.DataFrame = pd.read_csv(file_path, encoding='utf-8')

        # Заменяем NaN значения на None для корректной работы с JSON
        df = df.where(pd.notna(df), None)

        # Конвертируем DataFrame в список словарей
        transactions: List[Dict[str, Any]] = df.to_dict('records')

        logger.info(f"Успешно загружены данные из CSV {file_path}, количество транзакций: {len(transactions)}")
        return transactions

    except FileNotFoundError:
        error_msg = f"CSV файл не найден: {file_path}"
        logger.error(error_msg)
        raise FileNotFoundError(error_msg)

    except pd.errors.EmptyDataError:
        error_msg = f"CSV файл пуст: {file_path}"
        logger.error(error_msg)
        raise ValueError(error_msg)

    except Exception as e:
        error_msg = f"Ошибка при загрузке данных из CSV файла {file_path}: {str(e)}"
        logger.exception(error_msg)
        raise


def load_excel_data(file_path: str, sheet_name: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    Загружает данные операций из Excel файла.

    Args:
        file_path: Путь к Excel файлу
        sheet_name: Название листа (если None, загружается первый лист)

    Returns:
        Список словарей с транзакциями

    Raises:
        FileNotFoundError: Если файл не найден
        ValueError: Если ошибка обработки данных
    """
    try:
        logger.debug(f"Попытка загрузки данных из Excel файла: {file_path}")

        # Читаем Excel файл с помощью pandas
        if sheet_name:
            df: pd.DataFrame = pd.read_excel(file_path, sheet_name=sheet_name)
        else:
            df = pd.read_excel(file_path)

        # Заменяем NaN значения на None для корректной работы с JSON
        df = df.where(pd.notna(df), None)

        # Конвертируем DataFrame в список словарей
        transactions: List[Dict[str, Any]] = df.to_dict('records')

        logger.info(f"Успешно загружены данные из Excel {file_path}, количество транзакций: {len(transactions)}")
        return transactions

    except FileNotFoundError:
        error_msg = f"Excel файл не найден: {file_path}"
        logger.error(error_msg)
        raise FileNotFoundError(error_msg)

    except ValueError as e:
        error_msg = f"Ошибка при чтении Excel файла {file_path}: {str(e)}"
        logger.error(error_msg)
        raise ValueError(error_msg)

    except Exception as e:
        error_msg = f"Ошибка при загрузке данных из Excel файла {file_path}: {str(e)}"
        logger.exception(error_msg)
        raise


def load_json_data(file_path: str) -> List[Dict[str, Any]]:
    """
    Загружает данные операций из JSON файла.

    Args:
        file_path: Путь к JSON файлу

    Returns:
        Список операций

    Raises:
        FileNotFoundError: Если файл не найден
        ValueError: Если ошибка декодирования JSON
    """
    try:
        logger.debug(f"Попытка загрузки данных из JSON файла: {file_path}")

        with open(file_path, 'r', encoding='utf-8') as file:
            data: List[Dict[str, Any]] = json.load(file)

        logger.info(f"Успешно загружены данные из JSON {file_path}, количество операций: {len(data)}")
        return data

    except FileNotFoundError:
        error_msg = f"JSON файл не найден: {file_path}"
        logger.error(error_msg)
        raise FileNotFoundError(error_msg)

    except json.JSONDecodeError as e:
        error_msg = f"Ошибка декодирования JSON в файле {file_path}: {str(e)}"
        logger.error(error_msg)
        raise ValueError(error_msg)

    except Exception as e:
        error_msg = f"Неожиданная ошибка при загрузке данных из JSON {file_path}: {str(e)}"
        logger.exception(error_msg)
        raise


def detect_file_type(file_path: str) -> str:
    """
    Определяет тип файла по расширению.

    Args:
        file_path: Путь к файлу

    Returns:
        Тип файла: 'csv', 'excel', 'json' или 'unknown'
    """
    if file_path.lower().endswith('.csv'):
        return 'csv'
    elif file_path.lower().endswith(('.xlsx', '.xls')):
        return 'excel'
    elif file_path.lower().endswith('.json'):
        return 'json'
    else:
        return 'unknown'


def load_financial_data(file_path: str, **kwargs: Any) -> List[Dict[str, Any]]:
    """
    Универсальная функция для загрузки финансовых данных из различных форматов.

    Args:
        file_path: Путь к файлу
        **kwargs: Дополнительные параметры для загрузчиков

    Returns:
        Список словарей с транзакциями

    Raises:
        ValueError: Если формат файла не поддерживается
    """
    file_type = detect_file_type(file_path)

    logger.debug(f"Определен тип файла {file_path}: {file_type}")

    if file_type == 'csv':
        return load_csv_data(file_path)
    elif file_type == 'excel':
        sheet_name = kwargs.get('sheet_name')
        return load_excel_data(file_path, sheet_name)
    elif file_type == 'json':
        return load_json_data(file_path)
    else:
        error_msg = f"Неподдерживаемый формат файла: {file_path}"
        logger.error(error_msg)
        raise ValueError(error_msg)