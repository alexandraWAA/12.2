"""Основной модуль приложения."""
from src.masks.masks import get_mask_account, get_mask_card_number, test_masks_functions
from src.utils.utils import test_utils_functions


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