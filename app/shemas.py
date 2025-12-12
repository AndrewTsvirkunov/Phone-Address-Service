from pydantic import BaseModel, Field, BeforeValidator
from typing import Annotated
import re


def normalize_phone(phone: str) -> str:
    """
    Нормализует телефонный номер к формату +7XXXXXXXXXX.
    Args:
        phone (str): Входной телефонный номер (любой допустимый формат).
    Returns:
        str: Телефон в формате +7XXXXXXXXXX.
    Raises:
        ValueError: Если номер не начинается с 7 или 8, либо длина после очистки цифр не равна 11.
    """
    digits = re.sub(r"\D", "", phone)

    if digits.startswith("8"):
        digits = "7" + digits[1:]
    elif not digits.startswith("7"):
        raise ValueError("Phone number must start with 7 or 8")

    if len(digits) != 11:
        raise ValueError("Phone number must contain exactly 11 digits")

    return f"+{digits}"


PhoneNumber = Annotated[str, BeforeValidator(normalize_phone)]


class CreateRequest(BaseModel):
    phone: PhoneNumber = Field(..., examples=["+7(999)-123-45-67"])
    address: str = Field(..., examples=["Moscow, Vozdvizhenka, 12"])


class UpdateRequest(BaseModel):
    address: str = Field(..., examples=["Saint Petersburg, Nevsky Prospect, 10"])


class AddressResponse(BaseModel):
    phone: str
    address: str
