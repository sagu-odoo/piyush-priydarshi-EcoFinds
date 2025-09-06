
from pydantic import BaseModel
from typing import Optional, List



class ProductBase(BaseModel):
    title: str # [cite: 19]
    description: Optional[str] = None # [cite: 19]
    price: float # [cite: 19]
    category: str # [cite: 19]
    image_url: Optional[str] = None


class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int
    seller_id: int

    class Config:
        from_attributes = True # Pydantic v2 a.k.a orm_mode



class UserCreate(BaseModel):
    username: str # [cite: 18]
    email: str # [cite: 17]
    password: str # [cite: 17]


class User(BaseModel):
    id: int
    username: str
    email: str
    products: List[Product] = []

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None