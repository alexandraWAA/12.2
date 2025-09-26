"""Тесты для модуля загрузки данных."""
import json
from unittest.mock import mock_open, patch

import pandas as pd
import pytest

from src.data_loader.file_loader import (
    load_csv_data,
    load_excel_data,
    load_json_data,
    detect_file_type,
    load_financial_data
)


class TestDataLoader:
    """Тесты для загрузчиков данных."""

    def test_detect_file_type(self) -> None:
        """Тест определения типа файла."""
        assert detect_file_type('test.csv') == 'csv'
        assert detect_file_type('test.xlsx') == 'excel'
        assert detect_file_type('test.xls') == 'excel'
        assert detect_file_type('test.json') == 'json'
        assert detect_file_type('test.txt') == 'unknown'

    @patch('pandas.read_csv')
    def test_load_csv_data_success(self, mock_read_csv: pytest.MagicMock) -> None:
        """Тест успешной загрузки CSV данных."""
        # Mock DataFrame
        mock_df = pd.DataFrame([
            {'id': 1, 'amount': 100, 'description': 'Test1'},
            {'id': 2, 'amount': 200, 'description': 'Test2'}
        ])
        mock_read_csv.return_value = mock_df

        result = load_csv_data('test.csv')

        assert len(result) == 2
        assert result[0]['id'] == 1
        assert result[1]['description'] == 'Test2'
        mock_read_csv.assert_called_once_with('test.csv', encoding='utf-8')

    @patch('pandas.read_csv')
    def test_load_csv_data_file_not_found(self, mock_read_csv: pytest.MagicMock) -> None:
        """Тест загрузки CSV с несуществующим файлом."""
        mock_read_csv.side_effect = FileNotFoundError("File not found")

        with pytest.raises(FileNotFoundError):
            load_csv_data('nonexistent.csv')

    @patch('pandas.read_excel')
    def test_load_excel_data_success(self, mock_read_excel: pytest.MagicMock) -> None:
        """Тест успешной загрузки Excel данных."""
        mock_df = pd.DataFrame([
            {'id': 1, 'amount': 100, 'description': 'Test1'},
            {'id': 2, 'amount': 200, 'description': 'Test2'}
        ])
        mock_read_excel.return_value = mock_df

        result = load_excel_data('test.xlsx')

        assert len(result) == 2
        assert result[0]['id'] == 1
        mock_read_excel.assert_called_once_with('test.xlsx')

    @patch('pandas.read_excel')
    def test_load_excel_data_with_sheet_name(self, mock_read_excel: pytest.MagicMock) -> None:
        """Тест загрузки Excel данных с указанием листа."""
        mock_df = pd.DataFrame([{'id': 1, 'amount': 100}])
        mock_read_excel.return_value = mock_df

        result = load_excel_data('test.xlsx', sheet_name='Sheet1')

        assert len(result) == 1
        mock_read_excel.assert_called_once_with('test.xlsx', sheet_name='Sheet1')

    @patch('builtins.open', new_callable=mock_open, read_data='[{"id": 1, "amount": 100}]')
    def test_load_json_data_success(self, mock_file: pytest.MagicMock) -> None:
        """Тест успешной загрузки JSON данных."""
        result = load_json_data('test.json')

        assert len(result) == 1
        assert result[0]['id'] == 1
        assert result[0]['amount'] == 100

    @patch('builtins.open', new_callable=mock_open, read_data='invalid json')
    def test_load_json_data_invalid(self, mock_file: pytest.MagicMock) -> None:
        """Тест загрузки некорректного JSON."""
        with pytest.raises(ValueError):
            load_json_data('test.json')

    @patch('src.data_loader.file_loader.load_csv_data')
    def test_load_financial_data_csv(self, mock_load_csv: pytest.MagicMock) -> None:
        """Тест универсальной загрузки для CSV."""
        mock_data = [{'id': 1, 'amount': 100}]
        mock_load_csv.return_value = mock_data

        result = load_financial_data('test.csv')

        assert result == mock_data
        mock_load_csv.assert_called_once_with('test.csv')

    @patch('src.data_loader.file_loader.load_excel_data')
    def test_load_financial_data_excel(self, mock_load_excel: pytest.MagicMock) -> None:
        """Тест универсальной загрузки для Excel."""
        mock_data = [{'id': 1, 'amount': 100}]
        mock_load_excel.return_value = mock_data

        result = load_financial_data('test.xlsx')

        assert result == mock_data
        mock_load_excel.assert_called_once_with('test.xlsx', None)

    def test_load_financial_data_unknown_format(self) -> None:
        """Тест загрузки данных неизвестного формата."""
        with pytest.raises(ValueError):
            load_financial_data('test.unknown')