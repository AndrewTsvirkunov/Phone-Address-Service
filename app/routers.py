from fastapi import APIRouter, HTTPException, status

from app.shemas import CreateRequest, UpdateRequest, AddressResponse
from app.redis_client import get_redis
from app.utils import normalize_phone_or_422


router = APIRouter(prefix="/v1/phone", tags=["service"])


@router.get("/{phone}", response_model=AddressResponse)
async def get_address(phone: str):
    """
    Получение адреса по номеру телефона.
    Parameters:
        phone (str): Телефонный номер (любой допустимый формат, нормализуется в +7XXXXXXXXXX).
    Returns:
        AddressResponse: JSON с полями `phone` и `address`.
    Raises:
        HTTPException: 404 если телефон не найден.
    """
    redis_client = await get_redis()
    phone = normalize_phone_or_422(phone)

    raw_value = await redis_client.get(phone)
    if raw_value is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Phone not found")

    address = raw_value.decode("utf-8") if isinstance(raw_value, (bytes, bytearray)) else str(raw_value)

    return AddressResponse(phone=phone, address=address)


@router.post("", response_model=AddressResponse, status_code=status.HTTP_201_CREATED)
async def create_phone(payload: CreateRequest):
    """
    Создание новой записи телефон-адрес.
    Parameters:
        payload (CreateRequest): JSON с полями `phone` и `address`.
    Returns:
        AddressResponse: Созданная запись с нормализованным телефоном и адресом.
    Raises:
        HTTPException: 409 если телефон уже существует.
    """
    redis_client = await get_redis()
    phone = normalize_phone_or_422(payload.phone)

    exists = await redis_client.exists(phone)
    if exists:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Phone already exists")

    await redis_client.set(phone, payload.address)

    return AddressResponse(phone=phone, address=payload.address)


@router.put("/{phone}", response_model=AddressResponse)
async def update_phone(phone: str, payload: UpdateRequest):
    """
    Обновление адреса для существующего телефона.
    Parameters:
        phone (str): Телефонный номер (нормализуется в +7XXXXXXXXXX).
        payload (UpdateRequest): JSON с полем `address`.
    Returns:
        AddressResponse: Обновлённая запись с нормализованным телефоном и новым адресом.
    Raises:
        HTTPException: 404 если телефон не найден.
    """
    redis_client = await get_redis()
    phone = normalize_phone_or_422(phone)

    exists = await redis_client.exists(phone)
    if not exists:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Phone not found")

    await redis_client.set(phone, payload.address)

    return AddressResponse(phone=phone, address=payload.address)


@router.delete("/{phone}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_phone(phone: str):
    """
    Удаление записи по номеру телефона.
    Parameters:
        phone (str): Телефонный номер (нормализуется в +7XXXXXXXXXX).
    Returns:
        None
    Raises:
        HTTPException: 404 если телефон не найден.
    """
    redis_client = await get_redis()
    phone = normalize_phone_or_422(phone)
    deleted = await redis_client.delete(phone)
    if deleted == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Phone not found")
    return