"""Модуль утилит для работы с данными."""
import json
import logging
from datetime import datetime
from typing import Any, Dict, List

from src.data_loader.file_loader import load_financial_data
from src.logging_config.logger_config import get_utils_logger

# Инициализация логгера
logger: logging.Logger = get_utils_logger()


def load_operations_data(file_path: str) -> List[Dict[str, Any]]:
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
        logger.debug(f"Попытка загрузки данных из файла: {file_path}")

        with open(file_path, 'r', encoding='utf-8') as file:
            data: List[Dict[str, Any]] = json.load(file)

        logger.info(f"Успешно загружены данные из {file_path}, количество операций: {len(data)}")
        return data

    except FileNotFoundError:
        error_msg = f"Файл не найден: {file_path}"
        logger.error(error_msg)
        raise FileNotFoundError(error_msg)

    except json.JSONDecodeError as e:
        error_msg = f"Ошибка декодирования JSON в файле {file_path}: {str(e)}"
        logger.error(error_msg)
        raise ValueError(error_msg)

    except Exception as e:
        error_msg = f"Неожиданная ошибка при загрузке данных из {file_path}: {str(e)}"
        logger.exception(error_msg)
        raise


def filter_executed_operations(operations: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Фильтрует выполненные операции (со статусом EXECUTED).

    Args:
        operations: Список операций

    Returns:
        Отфильтрованный список выполненных операций
    """
    try:
        logger.debug(f"Начало фильтрации {len(operations)} операций")

        executed_operations = [
            op for op in operations
            if op.get('state') == 'EXECUTED'
        ]

        logger.info(f"Отфильтровано выполненных операций: {len(executed_operations)} из {len(operations)}")
        return executed_operations

    except Exception as e:
        error_msg = f"Ошибка при фильтрации операций: {str(e)}"
        logger.exception(error_msg)
        raise


def sort_operations_by_date(operations: List[Dict[str, Any]], reverse: bool = True) -> List[Dict[str, Any]]:
    """
    Сортирует операции по дате.

    Args:
        operations: Список операций
        reverse: В обратном порядке (по умолчанию True - от новых к старым)

    Returns:
        Отсортированный список операций
    """
    try:
        logger.debug(f"Начало сортировки {len(operations)} операций")

        def get_operation_date(operation: Dict[str, Any]) -> datetime:
            date_str = operation.get('date', '')
            return datetime.fromisoformat(date_str.replace('Z', '+00:00'))

        sorted_operations = sorted(operations, key=get_operation_date, reverse=reverse)

        logger.info(f"Успешно отсортировано {len(sorted_operations)} операций по дате")
        return sorted_operations

    except Exception as e:
        error_msg = f"Ошибка при сортировке операций по дате: {str(e)}"
        logger.exception(error_msg)
        raise


def format_operation(operation: Dict[str, Any]) -> str:
    """
    Форматирует операцию для вывода.

    Args:
        operation: Данные операции

    Returns:
        Отформатированная строка с информацией об операции
    """
    try:
        logger.debug(f"Форматирование операции: {operation.get('description', 'Unknown')}")

        date_str = operation.get('date', '')
        description = operation.get('description', '')
        from_account = operation.get('from', '')
        to_account = operation.get('to', '')
        amount = operation.get('operationAmount', {}).get('amount', '')
        currency = operation.get('operationAmount', {}).get('currency', {}).get('name', '')

        # Форматирование даты
        operation_date = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        formatted_date = operation_date.strftime('%d.%m.%Y')

        # Форматирование счетов
        formatted_from = from_account if from_account else ""
        formatted_to = to_account if to_account else ""

        result = f"{formatted_date} {description}\n"
        if formatted_from:
            result += f"{formatted_from} -> "
        result += f"{formatted_to}\n"
        result += f"{amount} {currency}"

        logger.debug(f"Успешно отформатирована операция: {description}")
        return result

    except Exception as e:
        error_msg = f"Ошибка при форматировании операции: {str(e)}"
        logger.exception(error_msg)
        raise


def test_utils_functions() -> None:
    """Тестирование функций модуля utils."""
    try:
        logger.info("Начало тестирования модуля utils")

        # Создаем тестовые данные
        test_data = [
            {
                "date": "2023-10-01T12:00:00.000Z",
                "description": "Test operation 1",
                "state": "EXECUTED",
                "from": "Счет 12345678901234567890",
                "to": "Счет 09876543210987654321",
                "operationAmount": {
                    "amount": "1000",
                    "currency": {"name": "USD"}
                }
            },
            {
                "date": "2023-09-01T12:00:00.000Z",
                "description": "Test operation 2",
                "state": "CANCELED",
                "to": "Счет 11112222333344445555",
                "operationAmount": {
                    "amount": "2000",
                    "currency": {"name": "EUR"}
                }
            }
        ]

        # Тестируем фильтрацию
        executed_ops = filter_executed_operations(test_data)
        logger.debug(f"Отфильтровано операций: {len(executed_ops)}")

        # Тестируем сортировку
        sorted_ops = sort_operations_by_date(test_data)
        logger.debug(f"Отсортировано операций: {len(sorted_ops)}")

        # Тестируем форматирование
        if test_data:
            formatted = format_operation(test_data[0])
            logger.debug(f"Пример форматирования: {formatted[:50]}...")

        logger.info("Тестирование модуля utils завершено успешно")

    except Exception as e:
        logger.error(f"Ошибка при тестировании модуля utils: {e}")
        raise


if __name__ == "__main__":
    test_utils_functions()

def load_operations_data(file_path: str) -> List[Dict[str, Any]]:
    """
    Загружает данные операций из файла (CSV, Excel, JSON).

    Args:
        file_path: Путь к файлу

    Returns:
        Список операций

    Raises:
        FileNotFoundError: Если файл не найден
        ValueError: Если ошибка обработки данных
    """
    try:
        logger.debug(f"Загрузка данных операций из файла: {file_path}")
        return load_financial_data(file_path)

    except Exception as e:
        logger.error(f"Ошибка при загрузке данных операций из {file_path}: {str(e)}")
        raise


def filter_executed_operations(operations: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Фильтрует выполненные операции (со статусом EXECUTED).

    Args:
        operations: Список операций

    Returns:
        Отфильтрованный список выполненных операций
    """
    try:
        logger.debug(f"Начало фильтрации {len(operations)} операций")

        executed_operations = [
            op for op in operations
            if op.get('state') == 'EXECUTED'
        ]

        logger.info(f"Отфильтровано выполненных операций: {len(executed_operations)} из {len(operations)}")
        return executed_operations

    except Exception as e:
        error_msg = f"Ошибка при фильтрации операций: {str(e)}"
        logger.exception(error_msg)
        raise


def sort_operations_by_date(operations: List[Dict[str, Any]], reverse: bool = True) -> List[Dict[str, Any]]:
    """
    Сортирует операции по дате.

    Args:
        operations: Список операций
        reverse: В обратном порядке (по умолчанию True - от новых к старым)

    Returns:
        Отсортированный список операций
    """
    try:
        logger.debug(f"Начало сортировки {len(operations)} операций")

        def get_operation_date(operation: Dict[str, Any]) -> datetime:
            date_str = operation.get('date', '')
            # Обработка разных форматов даты
            if 'T' in date_str:
                return datetime.fromisoformat(date_str.replace('Z', '+00:00'))
            else:
                return datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S') if date_str else datetime.min

        # Фильтруем операции с валидными датами
        operations_with_dates = [op for op in operations if op.get('date')]

        sorted_operations = sorted(operations_with_dates, key=get_operation_date, reverse=reverse)

        logger.info(f"Успешно отсортировано {len(sorted_operations)} операций по дате")
        return sorted_operations

    except Exception as e:
        error_msg = f"Ошибка при сортировке операций по дате: {str(e)}"
        logger.exception(error_msg)
        raise


def format_operation(operation: Dict[str, Any]) -> str:
    """
    Форматирует операцию для вывода.

    Args:
        operation: Данные операции

    Returns:
        Отформатированная строка с информацией об операции
    """
    try:
        logger.debug(f"Форматирование операции: {operation.get('description', 'Unknown')}")

        date_str = operation.get('date', '')
        description = operation.get('description', '')
        from_account = operation.get('from', '')
        to_account = operation.get('to', '')
        amount = operation.get('operationAmount', {}).get('amount', '')
        currency = operation.get('operationAmount', {}).get('currency', {}).get('name', '')

        # Форматирование даты
        try:
            if 'T' in date_str:
                operation_date = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
            else:
                operation_date = datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S')
            formatted_date = operation_date.strftime('%d.%m.%Y')
        except (ValueError, TypeError):
            formatted_date = "Дата неизвестна"

        # Форматирование счетов
        formatted_from = from_account if from_account else ""
        formatted_to = to_account if to_account else ""

        result = f"{formatted_date} {description}\n"
        if formatted_from:
            result += f"{formatted_from} -> "
        result += f"{formatted_to}\n"
        result += f"{amount} {currency}"

        logger.debug(f"Успешно отформатирована операция: {description}")
        return result

    except Exception as e:
        error_msg = f"Ошибка при форматировании операции: {str(e)}"
        logger.exception(error_msg)
        raise


def load_operations_data(file_path: str) -> List[Dict[str, Any]]:
    """
    Загружает данные операций из файла (CSV, Excel, JSON).

    Args:
        file_path: Путь к файлу

    Returns:
        Список операций

    Raises:
        FileNotFoundError: Если файл не найден
        ValueError: Если ошибка обработки данных
    """
    try:
        logger.debug(f"Загрузка данных операций из файла: {file_path}")
        return load_financial_data(file_path)

    except Exception as e:
        logger.error(f"Ошибка при загрузке данных операций из {file_path}: {str(e)}")
        raise


def sort_operations_by_date(operations: List[Dict[str, Any]], reverse: bool = True) -> List[Dict[str, Any]]:
    """
    Сортирует операции по дате.

    Args:
        operations: Список операций
        reverse: В обратном порядке (по умолчанию True - от новых к старым)

    Returns:
        Отсортированный список операций
    """
    try:
        logger.debug(f"Начало сортировки {len(operations)} операций")

        def get_operation_date(operation: Dict[str, Any]) -> datetime:
            date_str = operation.get('date', '')
            # Обработка разных форматов даты
            if 'T' in date_str:
                return datetime.fromisoformat(date_str.replace('Z', '+00:00'))
            else:
                return datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S') if date_str else datetime.min

        # Фильтруем операции с валидными датами
        operations_with_dates = [op for op in operations if op.get('date')]

        sorted_operations = sorted(operations_with_dates, key=get_operation_date, reverse=reverse)

        logger.info(f"Успешно отсортировано {len(sorted_operations)} операций по дате")
        return sorted_operations

    except Exception as e:
        error_msg = f"Ошибка при сортировке операций по дате: {str(e)}"
        logger.exception(error_msg)
        raise


def format_operation(operation: Dict[str, Any]) -> str:
    """
    Форматирует операцию для вывода.

    Args:
        operation: Данные операции

    Returns:
        Отформатированная строка с информацией об операции
    """
    try:
        logger.debug(f"Форматирование операции: {operation.get('description', 'Unknown')}")

        date_str = operation.get('date', '')
        description = operation.get('description', '')
        from_account = operation.get('from', '')
        to_account = operation.get('to', '')
        amount = operation.get('operationAmount', {}).get('amount', '')
        currency = operation.get('operationAmount', {}).get('currency', {}).get('name', '')

        # Форматирование даты
        try:
            if 'T' in date_str:
                operation_date = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
            else:
                operation_date = datetime.strptime(date_str, '%Y-%m-%d %H:%M:%S')
            formatted_date = operation_date.strftime('%d.%m.%Y')
        except (ValueError, TypeError):
            formatted_date = "Дата неизвестна"

        # Форматирование счетов
        formatted_from = from_account if from_account else ""
        formatted_to = to_account if to_account else ""

        result = f"{formatted_date} {description}\n"
        if formatted_from:
            result += f"{formatted_from} -> "
        result += f"{formatted_to}\n"
        result += f"Сумма: {amount} {currency}"

        logger.debug(f"Успешно отформатирована операция: {description}")
        return result

    except Exception as e:
        error_msg = f"Ошибка при форматировании операции: {str(e)}"
        logger.exception(error_msg)
        raise


def get_available_statuses(data: List[Dict[str, Any]]) -> List[str]:
    """
    Получает список доступных статусов операций.

    Args:
        data: Список операций

    Returns:
        Список уникальных статусов
    """
    try:
        statuses = set()
        for operation in data:
            status = operation.get('state')
            if status:
                statuses.add(status.upper())

        available_statuses = list(statuses)
        logger.debug(f"Найдены доступные статусы: {available_statuses}")
        return available_statuses

    except Exception as e:
        logger.error(f"Ошибка при получении доступных статусов: {str(e)}")
        return ['EXECUTED', 'CANCELED', 'PENDING']  # Стандартные статусы по умолчанию