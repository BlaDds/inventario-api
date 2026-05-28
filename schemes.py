from typing import Optional
from pydantic import BaseModel
'''
    Pydantic Schemes
'''
class ProductCreate(BaseModel):
    name: str
    price: Optional[str] = '0'
    stock: Optional[int] = 0

class ProductResponse(ProductCreate):
    id: int

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[str] = None
    stock: Optional[int] = None