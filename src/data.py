from pydantic import BaseModel, Field


class PhoneAddressBase(BaseModel):
    phone: str = Field(
        min_length=5,
        max_length=20,
        pattern=r"^\+?[1-9]\d{1,14}$",
        examples=["+79001234567"]
    )
    address: str = Field(
        min_length=3,
        max_length=255,
        examples=["Улица Пушкина, дом Колотушкина, 15"]
    )


class CreatePhoneAddressRequest(PhoneAddressBase):
    pass


class UpdateAddressRequest(BaseModel):
    address: str = Field(
        min_length=3,
        max_length=255,
        examples=["Новая улица, 10, кв. 5"]
    )


class AddressResponse(BaseModel):
    address: str
