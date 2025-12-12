from fastapi import Depends
from redis.asyncio import Redis
from typing import Optional

from app.core.redis_client import get_redis


class PhoneRepository:
    """
    Абстракция для работы с хранилищем телефон-адрес с использованием Redis.
    Attributes:
        redis (Redis): Клиент Redis для выполнения операций с базой данных.
    """

    def __init__(self, redis_client: Redis):
        """
        Инициализирует репозиторий с клиентом Redis.
        Args:
            redis_client (Redis): Асинхронный клиент Redis.
        """
        self.redis = redis_client

    async def get(self, phone: str) -> Optional[str]:
        """
        Получает адрес по номеру телефона.
        Args:
            phone (str): Номер телефона, по которому ищется адрес.
        Returns:
            Optional[str]: Адрес, связанный с номером телефона, или None, если телефон не найден.
        """
        return await self.redis.get(phone)

    async def exists(self, phone: str) -> bool:
        """
        Проверяет существование записи с указанным номером телефона.
        Args:
            phone (str): Номер телефона для проверки.
        Returns:
            bool: True, если запись существует, иначе False.
        """
        return await self.redis.exists(phone)

    async def set(self, phone: str, address: str) -> None:
        """
        Создает или обновляет запись телефон-адрес.
        Args:
            phone (str): Номер телефона,
            address (str): Адрес для сохранения.
        """
        await self.redis.set(phone, address)

    async def delete(self, phone: str) -> int:
        """
        Удаляет запись по номеру телефона.
        Args:
            phone (str): Номер телефона для удаления.
        Returns:
            int: Количество удалённых записей (0, если запись не найдена, 1 если удалена).
        """
        return await self.redis.delete(phone)


def get_phone_repository(redis: Redis = Depends(get_redis)) -> PhoneRepository:
    """
    Фабрика для получения экземпляра PhoneRepository с подключением к Redis.
    Args:
        redis (Redis, optional): Клиент Redis, через Depends(get_redis).
    Returns:
        PhoneRepository: Экземпляр репозитория для работы со связкой телефон-адрес.
    """
    return PhoneRepository(redis)