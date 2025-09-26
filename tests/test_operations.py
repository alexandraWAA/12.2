"""Тесты для модуля обработки операций."""
import pytest
from unittest.mock import patch

from src.operations.processor import (
    search_operations_by_description,
    count_operations_by_category,
    filter_operations_by_status,
    filter_rub_transactions
)


class TestOperationsProcessor:
    """Тесты для обработки операций."""

    def test_search_operations_by_description_success(self) -> None:
        """Тест успешного поиска операций по описанию."""
        data = [
            {'description': 'Перевод организации', 'amount': 100},
            {'description': 'Открытие вклада', 'amount': 200},
            {'description': 'Перевод с карты на карту', 'amount': 300}
        ]

        result = search_operations_by_description(data, 'перевод')

        assert len(result) == 2
        assert all('перевод' in op['description'].lower() for op in result)

    def test_search_operations_by_description_case_insensitive(self) -> None:
        """Тест поиска без учета регистра."""
        data = [
            {'description': 'Перевод организации', 'amount': 100},
            {'description': 'ОТКРЫТИЕ ВКЛАДА', 'amount': 200}
        ]

        result = search_operations_by_description(data, 'открытие')

        assert len(result) == 1
        assert result[0]['description'] == 'ОТКРЫТИЕ ВКЛАДА'

    def test_search_operations_by_description_empty(self) -> None:
        """Тест поиска с пустыми данными."""
        result = search_operations_by_description([], 'test')
        assert result == []

        result = search_operations_by_description([{'description': 'test'}], '')
        assert len(result) == 1

    def test_count_operations_by_category(self) -> None:
        """Тест подсчета операций по категориям."""
        data = [
            {'description': 'Перевод', 'amount': 100},
            {'description': 'Вклад', 'amount': 200},
            {'description': 'Перевод', 'amount': 300},
            {'description': 'Платеж', 'amount': 400}
        ]

        categories = ['Перевод', 'Вклад', 'Кредит']
        result = count_operations_by_category(data, categories)

        assert result['Перевод'] == 2
        assert result['Вклад'] == 1
        assert result['Кредит'] == 0

    def test_count_operations_by_category_case_insensitive(self) -> None:
        """Тест подсчета без учета регистра."""
        data = [
            {'description': 'ПЕРЕВОД', 'amount': 100},
            {'description': 'перевод', 'amount': 200},
            {'description': 'Вклад', 'amount': 300}
        ]

        result = count_operations_by_category(data, ['перевод', 'вклад'])

        assert result['перевод'] == 2
        assert result['вклад'] == 1

    def test_filter_operations_by_status(self) -> None:
        """Тест фильтрации операций по статусу."""
        data = [
            {'state': 'EXECUTED', 'amount': 100},
            {'state': 'CANCELED', 'amount': 200},
            {'state': 'EXECUTED', 'amount': 300},
            {'state': 'PENDING', 'amount': 400}
        ]

        result = filter_operations_by_status(data, 'executed')

        assert len(result) == 2
        assert all(op['state'].lower() == 'executed' for op in result)

    def test_filter_rub_transactions(self) -> None:
        """Тест фильтрации рублевых транзакций."""
        data = [
            {'operationAmount': {'currency': {'name': 'RUB'}}},
            {'operationAmount': {'currency': {'name': 'USD'}}},
            {'operationAmount': {'currency': {'name': 'руб'}}},
            {'operationAmount': {'currency': {'name': 'EUR'}}}
        ]

        result = filter_rub_transactions(data)

        assert len(result) == 2
        currencies = [op['operationAmount']['currency']['name'].lower() for op in result]
        assert all(cur in ['rub', 'руб'] for cur in currencies)

    def test_invalid_regex_pattern(self) -> None:
        """Тест обработки невалидного regex паттерна."""
        # Этот тест проверяет, что функция корректно обрабатывает ошибки regex
        data = [{'description': 'test', 'amount': 100}]

        # Обычные строки не должны вызывать ошибки
        result = search_operations_by_description(data, 'normal[string]')
        assert len(result) == 1


class TestUtils:
    """Тесты для утилит."""

    def test_get_available_statuses(self) -> None:
        """Тест получения доступных статусов."""
        from src.utils.utils import get_available_statuses

        data = [
            {'state': 'EXECUTED'},
            {'state': 'canceled'},
            {'state': 'EXECUTED'},
            {'state': 'PENDING'},
            {'state': ''},
            {'state': None}
        ]

        result = get_available_statuses(data)

        assert 'EXECUTED' in result
        assert 'CANCELED' in result
        assert 'PENDING' in result
        assert len(result) == 3