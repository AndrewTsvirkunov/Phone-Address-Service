from fastapi import APIRouter, Depends, status

from app.shemas import CreateRequest, UpdateRequest, AddressResponse, PhoneNumber
from app.services.phone_service import PhoneService, get_phone_service


router = APIRouter(prefix="/v1/phone", tags=["service"])


@router.get("/{phone}", response_model=AddressResponse)
async def get_address(
        phone: PhoneNumber,
        service: PhoneService = Depends(get_phone_service)
):
    """Получение сохраненного адреса по номеру телефона."""
    return await service.get(phone)


@router.post("", response_model=AddressResponse, status_code=status.HTTP_201_CREATED)
async def create_phone(
        payload: CreateRequest,
        service: PhoneService = Depends(get_phone_service)
):
    """Регистрация новой связки телефон-адрес."""
    return await service.create(payload.phone, payload.address)


@router.put("/{phone}", response_model=AddressResponse)
async def update_phone(
        phone: PhoneNumber,
        payload: UpdateRequest,
        service: PhoneService = Depends(get_phone_service)
):
    """Обновление адреса по номеру телефона."""
    return await service.update(phone, payload.address)


@router.delete("/{phone}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_phone(
        phone: PhoneNumber,
        service: PhoneService = Depends(get_phone_service)
):
    """Удаление связки телефон-адрес."""
    await service.delete(phone)
    return