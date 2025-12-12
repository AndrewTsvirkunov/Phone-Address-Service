import pytest


@pytest.mark.asyncio
async def test_health_check(async_client):
    response = await async_client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.asyncio
async def test_create_phone(async_client):
    """Проверяет создание новой связки телефон-адрес."""
    phone = "+79991234567"
    address = "Moscow, Vozdvizhenka, 12"

    response = await async_client.post("/v1/phone", json={"phone": phone, "address": address})
    assert response.status_code == 201
    data = response.json()
    assert data["phone"] == phone
    assert data["address"] == address


@pytest.mark.asyncio
async def test_get_phone(async_client):
    """Проверяет получение адреса по телефону."""
    phone = "+79991234567"
    address = "Moscow, Vozdvizhenka, 12"

    await async_client.post("/v1/phone", json={"phone": phone, "address": address})

    response = await async_client.get(f"/v1/phone/{phone}")
    assert response.status_code == 200
    data = response.json()
    assert data["address"] == address


@pytest.mark.asyncio
async def test_update_phone(async_client):
    """Проверяет обновление адреса по телефону."""
    phone = "+79991234567"
    address = "Moscow, Vozdvizhenka, 12"
    new_address = "Saint Petersburg, Nevsky Prospect, 10"

    await async_client.post("/v1/phone", json={"phone": phone, "address": address})

    response = await async_client.put(f"/v1/phone/{phone}", json={"address": new_address})
    assert response.status_code == 200
    data = response.json()
    assert data["address"] == new_address


@pytest.mark.asyncio
async def test_delete_phone(async_client):
    """Проверяет удаление связки телефон-адрес."""
    phone = "+79991234567"
    address = "Moscow, Vozdvizhenka, 12"

    await async_client.post("/v1/phone", json={"phone": phone, "address": address})

    response = await async_client.delete(f"/v1/phone/{phone}")
    assert response.status_code == 204

    response = await async_client.get(f"/v1/phone/{phone}")
    assert response.status_code == 404