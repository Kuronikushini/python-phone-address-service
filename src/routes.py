import redis
from fastapi import APIRouter

from src.data import AddressResponse, CreatePhoneAddressRequest, UpdateAddressRequest
from fastapi import Depends, HTTPException, status

from src.depends import get_redis_client

router = APIRouter(
    tags=["Phone-Adress"],
    prefix='/phone-address',
)


@router.get(
    "/{phone_number}",
    summary="Получить адрес по номеру телефона",
    status_code=status.HTTP_200_OK
)
async def get_address(
        phone_number: str,
        db: redis.Redis = Depends(get_redis_client)
) -> AddressResponse:
    address = await db.get(phone_number)
    if address is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Адрес для номера {phone_number} не найден"
        )
    return AddressResponse(address=address.decode('utf-8'))


@router.post(
    "/",
    summary="Создать новую запись телефон-адрес",
    status_code=status.HTTP_201_CREATED
)
async def create_phone_address(
    item: CreatePhoneAddressRequest,
    db: redis.Redis = Depends(get_redis_client)
) -> AddressResponse:
    if await db.exists(item.phone):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Запись для номера {item.phone} уже существует. Используйте PUT для обновления."
        )

    await db.set(item.phone, item.address)
    return AddressResponse(address=item.address)


@router.put(
    "/{phone_number}",
    summary="Обновить существующую запись",
    status_code=status.HTTP_200_OK
)
async def update_address(
    phone_number: str,
    item: UpdateAddressRequest,
    db: redis.Redis = Depends(get_redis_client)
) -> AddressResponse:
    if not await db.exists(phone_number):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Запись для номера {phone_number} не найдена."
        )

    await db.set(phone_number, item.address)
    return AddressResponse(address=item.address)


@router.delete(
    "/{phone_number}",
    summary="Удалить запись",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_phone_address(
        phone_number: str,
        db: redis.Redis = Depends(get_redis_client)
):
    deleted_count = await db.delete(phone_number)
    if deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Запись для номера {phone_number} не найдена."
        )
    return {}
