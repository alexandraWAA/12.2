"""Основной модуль приложения с пользовательским интерфейсом."""
import os
from typing import List, Dict, Any, Optional

from src.data_loader.file_loader import load_financial_data, detect_file_type
from src.operations.processor import (
    search_operations_by_description,
    count_operations_by_category,
    filter_operations_by_status,
    filter_rub_transactions
)
from src.utils.utils import sort_operations_by_date, format_operation, get_available_statuses
from src.logging_config.logger_config import get_utils_logger

# Инициализация логгера
logger = get_utils_logger()


class BankTransactionProcessor:
    """Класс для обработки банковских транзакций с пользовательским интерфейсом."""

    def __init__(self) -> None:
        """Инициализация процессора транзакций."""
        self.data: List[Dict[str, Any]] = []
        self.filtered_data: List[Dict[str, Any]] = []

    def display_welcome_message(self) -> None:
        """Выводит приветственное сообщение."""
        print("Привет! Добро пожаловать в программу работы с банковскими транзакциями.")
        print("Выберите необходимый пункт меню:")
        print("1. Получить информацию о транзакциях из JSON-файла")
        print("2. Получить информацию о транзакциях из CSV-файла")
        print("3. Получить информацию о транзакциях из XLSX-файла")

    def get_file_choice(self) -> str:
        """Получает выбор файла от пользователя."""
        while True:
            try:
                choice = input("Введите номер пункта меню (1-3): ").strip()
                if choice in ['1', '2', '3']:
                    return choice
                else:
                    print("Пожалуйста, введите число от 1 до 3")
            except KeyboardInterrupt:
                print("\nПрограмма прервана пользователем")
                exit()
            except Exception as e:
                print(f"Ошибка ввода: {e}")

    def get_file_path(self, choice: str) -> str:
        """Определяет путь к файлу на основе выбора пользователя."""
        file_extensions = {
            '1': '.json',
            '2': '.csv',
            '3': '.xlsx'
        }

        extension = file_extensions[choice]
        default_files = {
            '.json': 'transactions.json',
            '.csv': 'transactions.csv',
            '.xlsx': 'transactions.xlsx'
        }

        default_file = default_files[extension]

        if os.path.exists(default_file):
            return default_file
        else:
            print(f"Файл {default_file} не найден.")
            while True:
                file_path = input(f"Введите путь к {extension.upper()} файлу: ").strip()
                if os.path.exists(file_path):
                    return file_path
                else:
                    print(f"Файл {file_path} не существует. Попробуйте снова.")

    def load_transactions(self, file_path: str) -> bool:
        """Загружает транзакции из файла."""
        try:
            print(f"Для обработки выбран {detect_file_type(file_path).upper()} файл: {file_path}")
            self.data = load_financial_data(file_path)
            print(f"Успешно загружено {len(self.data)} транзакций")
            logger.info(f"Загружено {len(self.data)} транзакций из {file_path}")
            return True
        except Exception as e:
            print(f"Ошибка при загрузке файла: {e}")
            logger.error(f"Ошибка загрузки файла {file_path}: {e}")
            return False

    def get_status_filter(self) -> Optional[str]:
        """Получает статус для фильтрации от пользователя."""
        available_statuses = get_available_statuses(self.data)

        print("Введите статус, по которому необходимо выполнить фильтрацию.")
        print(f"Доступные для фильтровки статусы: {', '.join(available_statuses)}")

        while True:
            try:
                status = input("Статус: ").strip().upper()
                if not status:
                    print("Статус не может быть пустым. Попробуйте снова.")
                    continue

                # Проверяем, что статус доступен (регистронезависимо)
                normalized_available = [s.upper() for s in available_statuses]
                if status in normalized_available:
                    print(f"Операции отфильтрованы по статусу '{status}'")
                    return status
                else:
                    print(f"Статус операции '{status}' недоступен.")
                    print(f"Доступные для фильтровки статусы: {', '.join(available_statuses)}")

            except KeyboardInterrupt:
                print("\nПрограмма прервана пользователем")
                return None
            except Exception as e:
                print(f"Ошибка ввода: {e}")

    def ask_yes_no_question(self, question: str) -> bool:
        """Задает вопрос Да/Нет и возвращает boolean."""
        while True:
            try:
                answer = input(f"{question} (Да/Нет): ").strip().lower()
                if answer in ['да', 'д', 'yes', 'y']:
                    return True
                elif answer in ['нет', 'н', 'no', 'n']:
                    return False
                else:
                    print("Пожалуйста, ответьте 'Да' или 'Нет'")
            except KeyboardInterrupt:
                print("\nПрограмма прервана пользователем")
                return False
            except Exception as e:
                print(f"Ошибка ввода: {e}")

    def get_sort_direction(self) -> bool:
        """Получает направление сортировки от пользователя."""
        while True:
            try:
                direction = input("Отсортировать по возрастанию или по убыванию? ").strip().lower()
                if direction in ['по убыванию', 'убыванию', 'убывание', 'desc', 'reverse']:
                    return True  # reverse=True для убывания
                elif direction in ['по возрастанию', 'возрастанию', 'возрастание', 'asc', 'normal']:
                    return False  # reverse=False для возрастания
                else:
                    print("Пожалуйста, укажите 'по возрастанию' или 'по убыванию'")
            except KeyboardInterrupt:
                print("\nПрограмма прервана пользователем")
                return True
            except Exception as e:
                print(f"Ошибка ввода: {e}")

    def apply_filters(self, status: str) -> None:
        """Применяет все фильтры к данным."""
        try:
            # Фильтрация по статусу
            self.filtered_data = filter_operations_by_status(self.data, status)

            # Сортировка по дате
            sort_by_date = self.ask_yes_no_question("Отсортировать операции по дате?")
            if sort_by_date:
                reverse = self.get_sort_direction()
                self.filtered_data = sort_operations_by_date(self.filtered_data, reverse)

            # Фильтрация рублевых транзакций
            rub_only = self.ask_yes_no_question("Выводить только рублевые транзакции?")
            if rub_only:
                self.filtered_data = filter_rub_transactions(self.filtered_data)

            # Поиск по описанию
            search_by_desc = self.ask_yes_no_question("Отфильтровать список транзакций по определенному слову в описании?")
            if search_by_desc:
                search_term = input("Введите слово для поиска в описании: ").strip()
                if search_term:
                    self.filtered_data = search_operations_by_description(self.filtered_data, search_term)

        except Exception as e:
            print(f"Ошибка при применении фильтров: {e}")
            logger.error(f"Ошибка применения фильтров: {e}")

    def display_results(self) -> None:
        """Отображает результаты фильтрации."""
        print("\nРаспечатываю итоговый список транзакций...")
        print("=" * 60)

        if not self.filtered_data:
            print("Не найдено ни одной транзакции, подходящей под ваши условия фильтрации")
            return

        print(f"Всего банковских операций в выборке: {len(self.filtered_data)}\n")

        for i, operation in enumerate(self.filtered_data, 1):
            formatted_operation = format_operation(operation)
            print(formatted_operation)
            print("-" * 50)

            # Ограничиваем вывод 20 операциями для удобства просмотра
            if i >= 20:
                print("... и еще операций (показаны первые 20)")
                break

        # Показываем статистику по категориям
        if self.filtered_data:
            self.show_category_statistics()

    def show_category_statistics(self) -> None:
        """Показывает статистику по категориям операций."""
        try:
            # Получаем уникальные категории из описаний
            categories = set()
            for operation in self.filtered_data:
                description = operation.get('description', '')
                if description:
                    categories.add(description)

            if categories:
                category_stats = count_operations_by_category(self.filtered_data, list(categories))
                print("\nСтатистика по категориям операций:")
                for category, count in category_stats.items():
                    if count > 0:
                        print(f"  {category}: {count} операций")

        except Exception as e:
            logger.error(f"Ошибка при выводе статистики: {e}")

    def run(self) -> None:
        """Основной метод запуска приложения."""
        try:
            self.display_welcome_message()
            choice = self.get_file_choice()
            file_path = self.get_file_path(choice)

            if not self.load_transactions(file_path):
                return

            status = self.get_status_filter()
            if status is None:
                return

            self.apply_filters(status)
            self.display_results()

            print("\nРабота программы завершена успешно!")

        except KeyboardInterrupt:
            print("\nПрограмма прервана пользователем")
        except Exception as e:
            print(f"Критическая ошибка: {e}")
            logger.exception(f"Критическая ошибка в основном цикле: {e}")


def main() -> None:
    """Основная функция приложения."""
    processor = BankTransactionProcessor()
    processor.run()


if __name__ == "__main__":
    main()