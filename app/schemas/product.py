from pydantic import BaseModel, Field, field_validator
from typing import Optional


class ProductCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    price: float = Field(..., gt=0)

    @field_validator("name")
    @classmethod
    def name_cannot_be_admin(cls, value):
        if value.lower() == "admin":
            raise ValueError("Invalid product name")
        return value

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=3, max_length=100)
    price: Optional[float] = Field(None, gt=0)

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):
        if value is not None and value.lower() == "admin":
            raise ValueError("Product name cannot be 'admin'")
        return value

class ProductResponse(BaseModel):
    id: int = Field(..., gt=0)
    name: str = Field(..., min_length=3, max_length=100)
    price: float = Field(..., gt=0)

