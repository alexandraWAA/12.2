"""Пакет для обработки банковских операций."""
from .processor import search_operations_by_description, count_operations_by_category

__all__ = ['search_operations_by_description', 'count_operations_by_category']