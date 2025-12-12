import os
from redis.asyncio import from_url
from redis import Redis


REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

_redis = None

async def get_redis() -> Redis:
    """
    Возвращает глобальный асинхронный клиент Redis.
    Returns:
        Асинхронный клиент Redis.
    Notes:
        - Использует глобальную переменную `_redis` для повторного использования соединения.
        - Если `_redis` ещё не создан, создаёт новое соединение с REDIS_URL.
    """
    global _redis
    if _redis is None:
        _redis = from_url(REDIS_URL, encoding="utf-8", decode_responses=False)
    return _redis