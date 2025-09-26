"""Основной модуль приложения."""
import os
from typing import List, Dict, Any

from src.data_loader.file_loader import load_financial_data, detect_file_type
from src.masks.masks import get_mask_account, get_mask_card_number, test_masks_functions
from src.utils.utils import filter_executed_operations, sort_operations_by_date, format_operation, test_utils_functions


def main() -> None:
    """Основная функция приложения."""
    print("Запуск тестирования модулей с логированием...")

    try:
        # Тестируем модуль masks
        print("Тестирование модуля masks...")
        test_masks_functions()

        # Тестируем модуль utils
        print("Тестирование модуля utils...")
        test_utils_functions()

        print("Все тесты пройдены успешно!")
        print("Логи сохранены в папке logs/")

    except Exception as e:
        print(f"Ошибка при выполнении тестов: {e}")


if __name__ == "__main__":
    main()
def demonstrate_data_loading() -> None:
    """Демонстрация загрузки данных из разных форматов."""
    print("Демонстрация загрузки данных из разных форматов:")

    # Создаем тестовые файлы
    test_files = [
        'transactions.csv',
        'transactions_excel.xlsx',
        'transactions.json'
    ]

    for file_path in test_files:
        if os.path.exists(file_path):
            try:
                file_type = detect_file_type(file_path)
                print(f"\nЗагрузка {file_type.upper()} файла: {file_path}")

                data = load_financial_data(file_path)
                executed_ops = filter_executed_operations(data)
                sorted_ops = sort_operations_by_date(executed_ops[:3])  # Берем первые 3

                print(f"Загружено операций: {len(data)}")
                print(f"Выполненных операций: {len(executed_ops)}")
                print("Последние 3 операции:")

                for op in sorted_ops[:3]:
                    formatted = format_operation(op)
                    print(f"\n{formatted}")
                    print("-" * 50)

            except Exception as e:
                print(f"Ошибка при обработке файла {file_path}: {e}")
        else:
            print(f"\nФайл {file_path} не найден. Скачайте его для тестирования.")


def main() -> None:
    """Основная функция приложения."""
    print("Банковское приложение с поддержкой CSV, Excel и JSON")
    print("=" * 60)

    try:
        # Демонстрация работы с разными форматами
        demonstrate_data_loading()

        # Тестирование базовых модулей
        print("\nТестирование модулей:")
        test_masks_functions()
        test_utils_functions()

        print("\nВсе операции завершены успешно!")
        print("Логи сохранены в папке logs/")

    except Exception as e:
        print(f"Ошибка при выполнении приложения: {e}")


if __name__ == "__main__":
    main()