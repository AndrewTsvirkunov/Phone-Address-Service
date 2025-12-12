import pytest
from fastapi import HTTPException


@pytest.mark.asyncio
async def test_service_create(phone_service):
    """Проверяет создание новой связки телефон-адрес."""
    phone = "+79991234567"
    address = "Moscow, Vozdvizhenka, 12"

    resp = await phone_service.create(phone, address)
    assert resp.phone == phone
    assert resp.address == address


@pytest.mark.asyncio
async def test_service_create_duplicate_raises(phone_service):
    """Проверяет, что дублирующий create вызывает 409 Conflict."""
    phone = "+79991234567"
    address = "Moscow, Vozdvizhenka, 12"

    await phone_service.create(phone, address)

    with pytest.raises(HTTPException) as e:
        await phone_service.create(phone, address)
    assert e.value.status_code == 409


@pytest.mark.asyncio
async def test_service_get(phone_service):
    """Проверяет получение адреса по телефону."""
    phone = "+79991234567"
    address = "Moscow, Vozdvizhenka, 12"

    await phone_service.create(phone, address)
    resp = await phone_service.get(phone)
    assert resp.phone == phone
    assert resp.address == address


@pytest.mark.asyncio
async def test_service_update(phone_service):
    """Проверяет обновление адреса по телефону."""
    phone = "+79991234567"
    address = "Moscow, Vozdvizhenka, 12"
    new_address = "Saint Petersburg, Nevsky Prospect, 10"

    await phone_service.create(phone, address)
    resp = await phone_service.update(phone, new_address)
    assert resp.address == new_address


@pytest.mark.asyncio
async def test_service_delete(phone_service):
    """Проверяет удаление связки телефон-адрес."""
    phone = "+79991234567"
    address = "Moscow, Vozdvizhenka, 12"

    await phone_service.create(phone, address)
    await phone_service.delete(phone)

    with pytest.raises(HTTPException) as e:
        await phone_service.get(phone)
    assert e.value.status_code == 404