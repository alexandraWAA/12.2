"""Модуль для работы с масками карт и счетов."""
import logging
from typing import Union

from src.logging_config.logger_config import get_masks_logger

# Инициализация логгера
logger: logging.Logger = get_masks_logger()


def get_mask_card_number(card_number: Union[str, int]) -> str:
    """
    Возвращает маску номера карты.

    Args:
        card_number: Номер карты (16 цифр)

    Returns:
        Маскированный номер карты в формате XXXX XX** **** XXXX

    Raises:
        ValueError: Если номер карты некорректен
    """
    try:
        card_str = str(card_number).replace(" ", "")

        logger.debug(f"Начало обработки номера карты: {card_number}")

        if len(card_str) != 16 or not card_str.isdigit():
            error_msg = f"Некорректный номер карты: {card_number}. Ожидается 16 цифр, получено {len(card_str)}"
            logger.error(error_msg)
            raise ValueError(error_msg)

        masked_number = f"{card_str[:4]} {card_str[4:6]}** **** {card_str[-4:]}"
        logger.info(f"Успешно сгенерирована маска для карты: {masked_number}")
        return masked_number

    except ValueError as ve:
        # Перевыбрасываем ValueError без логирования, т.к. уже залогировали
        raise ve
    except Exception as e:
        logger.exception(f"Неожиданная ошибка при генерации маски карты для {card_number}: {str(e)}")
        raise


def get_mask_account(account_number: Union[str, int]) -> str:
    """
    Возвращает маску номера счета.

    Args:
        account_number: Номер счета (20 цифр)

    Returns:
        Маскированный номер счета в формате **XXXX

    Raises:
        ValueError: Если номер счета некорректен
    """
    try:
        account_str = str(account_number).replace(" ", "")

        logger.debug(f"Начало обработки номера счета: {account_number}")

        if len(account_str) != 20 or not account_str.isdigit():
            error_msg = f"Некорректный номер счета: {account_number}. Ожидается 20 цифр, получено {len(account_str)}"
            logger.error(error_msg)
            raise ValueError(error_msg)

        masked_account = f"**{account_str[-4:]}"
        logger.info(f"Успешно сгенерирована маска для счета: {masked_account}")
        return masked_account

    except ValueError as ve:
        raise ve
    except Exception as e:
        logger.exception(f"Неожиданная ошибка при генерации маски счета для {account_number}: {str(e)}")
        raise


# Тестовые функции для демонстрации логирования
def test_masks_functions() -> None:
    """Тестирование функций модуля masks."""
    try:
        logger.info("Начало тестирования модуля masks")

        # Тест успешных случаев
        card_mask = get_mask_card_number("1234567890123456")
        logger.debug(f"Тест карты пройден: {card_mask}")

        account_mask = get_mask_account("12345678901234567890")
        logger.debug(f"Тест счета пройден: {account_mask}")

        # Тест ошибочных случаев
        try:
            get_mask_card_number("123")
        except ValueError:
            logger.warning("Ожидаемая ошибка при тесте некорректной карты")

        try:
            get_mask_account("123")
        except ValueError:
            logger.warning("Ожидаемая ошибка при тесте некорректного счета")

        logger.info("Тестирование модуля masks завершено успешно")

    except Exception as e:
        logger.error(f"Ошибка при тестировании модуля masks: {e}")
        raise


if __name__ == "__main__":
    test_masks_functions()