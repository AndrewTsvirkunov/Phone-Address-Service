import pytest_asyncio
from fakeredis.aioredis import FakeRedis
from httpx import AsyncClient, ASGITransport

from app.repositories.phone_repository import PhoneRepository
from app.services.phone_service import PhoneService, get_phone_service
from app.main import app


@pytest_asyncio.fixture
async def fake_redis():
    """
    Создаёт асинхронный клиент FakeRedis для тестов.

    Используется для unit-тестов репозитория и сервиса без реального Redis.
    После теста очищает все данные и закрывает соединение.

    Yields:
       FakeRedis: Асинхронный клиент Redis для тестов.
    """
    redis_client = FakeRedis()
    yield redis_client
    await redis_client.flushall()
    await redis_client.aclose()


@pytest_asyncio.fixture
async def phone_repo(fake_redis):
    """
    Создаёт репозиторий PhoneRepository с тестовым Redis.
    Args:
       fake_redis (FakeRedis): Фикстура с асинхронным FakeRedis.
    Returns:
       PhoneRepository: Репозиторий для работы с телефон-адрес связками.
    """
    return PhoneRepository(fake_redis)


@pytest_asyncio.fixture
async def phone_service(phone_repo):
    """
    Создаёт PhoneService для unit-тестов.
    Args:
        phone_repo (PhoneRepository): Фикстура с репозиторием.
    Returns:
        PhoneService: Сервис для работы с телефон-адрес связками.
    """
    return PhoneService(phone_repo)


@pytest_asyncio.fixture
async def async_client():
    """
    Создаёт асинхронный HTTP клиент для интеграционных тестов FastAPI.

    Фикстура подменяет зависимость get_phone_service на тестовый сервис
    с изолированным FakeRedis, чтобы данные не сохранялись между тестами
    и не использовался реальный Redis.

    Yields:
        AsyncClient: Асинхронный клиент для выполнения HTTP-запросов к FastAPI.
    """
    fake_repo = PhoneRepository(FakeRedis())
    test_service = PhoneService(fake_repo)

    app.dependency_overrides[get_phone_service] = lambda: test_service

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        yield client