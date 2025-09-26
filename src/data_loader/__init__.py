"""Пакет для загрузки данных из различных форматов файлов."""
from .file_loader import load_csv_data, load_excel_data, load_json_data

__all__ = ['load_csv_data', 'load_excel_data', 'load_json_data']