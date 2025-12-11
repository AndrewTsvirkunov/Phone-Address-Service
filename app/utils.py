import re
from fastapi import HTTPException


def normalize_phone(phone: str) -> str:
    """
    Нормализует телефонный номер к формату +7XXXXXXXXXX.
    Parameters:
        phone (str): Входной телефонный номер (любой допустимый формат).
    Returns:
        str: Телефон в формате +7XXXXXXXXXX.
    Raises:
        ValueError: Если номер не начинается с 7 или 8, либо длина после очистки цифр не равна 11.
    """
    digits = re.sub(r"\D", "", phone)

    if digits.startswith("8"):
        digits = "7" + digits[1:]
    elif digits.startswith("7"):
        digits = digits
    else:
        raise ValueError("Phone number must start with 7 or 8")

    if len(digits) != 11:
        raise ValueError("Phone number must have 11 digits")

    return f"+{digits}"


def normalize_phone_or_422(phone: str) -> str:
    """
    Нормализует телефонный номер и выбрасывает HTTPException при ошибке.
    Parameters:
        phone (str): Входной телефонный номер.
    Returns:
        str: Телефон в формате +7XXXXXXXXXX.
    Raises:
        HTTPException (422): Если номер некорректен.
    """
    try:
        return normalize_phone(phone)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
