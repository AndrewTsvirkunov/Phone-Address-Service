import pytest
from app.shemas import normalize_phone


@pytest.mark.parametrize(
    "input_phone, expected",
    [
        ("89991234567", "+79991234567"),
        ("+7(999)123-45-67", "+79991234567"),
        ("7 999 123 45 67", "+79991234567"),
    ]
)
def test_normalize_phone_valid(input_phone, expected):
    assert normalize_phone(input_phone) == expected


@pytest.mark.parametrize(
    "input_phone",
    ["9991234567", "61234567890", "123"]
)
def test_normalize_phone_invalid(input_phone):
    with pytest.raises(ValueError):
        normalize_phone(input_phone)