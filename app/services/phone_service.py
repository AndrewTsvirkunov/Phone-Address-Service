from fastapi import Depends, HTTPException, status

from app.shemas import AddressResponse
from app.repositories.phone_repository import PhoneRepository, get_phone_repository


class PhoneService:
    """Бизнес-логика сервиса управления связками телефон-адрес.

    Класс инкапсулирует правила работы с данными, такие как:
    - проверка существования записи
    - создание, обновление и удаление
    - генерация корректных HTTP исключений при ошибках.

    Attributes:
        repo (PhoneRepository): Репозиторий для взаимодействия с Redis.
    """

    def __init__(self, repo: PhoneRepository):
        """
        Инициализирует сервис с репозиторием.
        Args:
            repo (PhoneRepository): Репозиторий для операций с данными.
        """
        self.repo = repo

    async def get(self, phone: str) -> AddressResponse:
        """
        Получает адрес по номеру телефона.
        Args:
            phone (str): Номер телефона.
        Returns:
            AddressResponse: Объект с номером телефона и адресом.
        Raises:
            HTTPException: Если телефон не найден (404).
        """
        raw_value = await self.repo.get(phone)

        if raw_value is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Phone not found")

        address = raw_value.decode("utf-8") if isinstance(raw_value, (bytes, bytearray)) else str(raw_value)
        return AddressResponse(phone=phone, address=address)

    async def create(self, phone: str, address: str) -> AddressResponse:
        """
        Создает новую запись телефон-адрес.
        Args:
            phone (str): Номер телефона,
            address (str): Адрес для сохранения.
        Returns:
            AddressResponse: Созданная запись с номером телефона и адресом.
        Raises:
            HTTPException: Если телефон уже существует (409).
        """
        exists = await self.repo.exists(phone)

        if exists:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Phone already exists")

        await self.repo.set(phone, address)
        return AddressResponse(phone=phone, address=address)

    async def update(self, phone: str, address: str) -> AddressResponse:
        """
        Обновляет адрес для существующего телефона.
        Args:
            phone (str): Номер телефона,
            address (str): Новый адрес.
        Returns:
            AddressResponse: Обновлённая запись с номером телефона и адресом.
        Raises:
            HTTPException: Если телефон не найден (404).
        """
        exists = await self.repo.exists(phone)

        if not exists:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Phone not found")

        await self.repo.set(phone, address)
        return AddressResponse(phone=phone, address=address)

    async def delete(self, phone: str) -> None:
        """
        Удаляет запись по номеру телефона.
        Args:
            phone (str): Номер телефона для удаления.
        Raises:
            HTTPException: Если телефон не найден (404).
        """
        deleted = await self.repo.delete(phone)
        if deleted == 0:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Phone not found")
        return


def get_phone_service(repo: PhoneRepository = Depends(get_phone_repository)) -> PhoneService:
    """
    Фабрика для получения экземпляра PhoneService с внедрением PhoneRepository через Depends.
    Args:
        repo (PhoneRepository, optional): Репозиторий для работы с данными.
    Returns:
        PhoneService: Экземпляр сервиса для работы со связкой телефон-адрес.
    """
    return PhoneService(repo)