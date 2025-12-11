from pydantic import BaseModel, Field, field_validator
import re


class CreateRequest(BaseModel):
    phone: str = Field(..., examples=["+7(999)-123-45-67"])
    address: str = Field(..., examples=["Moscow, Vozdvizhenka, 12"])


class UpdateRequest(BaseModel):
    address: str = Field(..., examples=["Saint Petersburg, Nevsky Prospect, 10"])


class AddressResponse(BaseModel):
    phone: str
    address: str
