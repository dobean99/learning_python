from enum import Enum
from pydantic import BaseModel, Field, EmailStr
from typing import Optional

# ----- Product domain -----
class Category(str, Enum):
    electronics = "electronics"
    fashion = "fashion"
    grocery = "grocery"
    books = "books"
    other = "other"

class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, examples=["Laptop 14in"])
    category: Category = Category.other
    price: float = Field(..., ge=0, examples=[999.99])
    in_stock: bool = True
    tags: list[str] = Field(default_factory=list, max_items=10)

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1)
    category: Optional[Category] = None
    price: Optional[float] = Field(None, ge=0)
    in_stock: Optional[bool] = None
    tags: Optional[list[str]] = None

class ProductOut(ProductBase):
    id: int

# ----- User domain -----
class UserBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=60, examples=["Ada Lovelace"])
    email: EmailStr
    is_active: bool = True

class UserCreate(UserBase):
    pass

class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=60)
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None

class UserOut(UserBase):
    id: int
