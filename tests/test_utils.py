"""Тесты для модуля утилит."""
from datetime import datetime
from unittest.mock import patch

import pytest

from src.utils.utils import (
    filter_executed_operations,
    sort_operations_by_date,
    format_operation,
    load_operations_data
)


class TestUtils:
    """Тесты для утилит."""

    def test_filter_executed_operations(self) -> None:
        """Тест фильтрации выполненных операций."""
        operations = [
            {'id': 1, 'state': 'EXECUTED', 'amount': 100},
            {'id': 2, 'state': 'CANCELED', 'amount': 200},
            {'id': 3, 'state': 'EXECUTED', 'amount': 300}
        ]

        result = filter_executed_operations(operations)

        assert len(result) == 2
        assert all(op['state'] == 'EXECUTED' for op in result)

    def test_sort_operations_by_date(self) -> None:
        """Тест сортировки операций по дате."""
        operations = [
            {'id': 1, 'date': '2023-01-01T12:00:00.000Z', 'amount': 100},
            {'id': 2, 'date': '2023-03-01T12:00:00.000Z', 'amount': 200},
            {'id': 3, 'date': '2023-02-01T12:00:00.000Z', 'amount': 300}
        ]

        result = sort_operations_by_date(operations)

        assert result[0]['id'] == 2  # Самая поздняя дата
        assert result[1]['id'] == 3
        assert result[2]['id'] == 1  # Самая ранняя дата

    def test_format_operation(self) -> None:
        """Тест форматирования операции."""
        operation = {
            'date': '2023-01-01T12:00:00.000Z',
            'description': 'Test operation',
            'from': 'Счет 1234',
            'to': 'Счет 5678',
            'operationAmount': {
                'amount': '1000',
                'currency': {'name': 'USD'}
            }
        }

        result = format_operation(operation)

        assert '01.01.2023' in result
        assert 'Test operation' in result
        assert '1000 USD' in result

    @patch('src.utils.utils.load_financial_data')
    def test_load_operations_data(self, mock_load_data: pytest.MagicMock) -> None:
        """Тест загрузки данных операций."""
        mock_data = [{'id': 1, 'amount': 100}]
        mock_load_data.return_value = mock_data

        result = load_operations_data('test.csv')

        assert result == mock_data
        mock_load_data.assert_called_once_with('test.csv')