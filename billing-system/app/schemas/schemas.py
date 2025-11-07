from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

class ProductBase(BaseModel):
    name: str
    product_id: str
    available_stock: int
    price: float

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int
    
    class Config:
        from_attributes = True

class BillItemBase(BaseModel):
    product_id: int
    quantity: int

class BillItemCreate(BillItemBase):
    pass

class BillItem(BillItemBase):
    id: int
    unit_price: float
    total_price: float
    
    class Config:
        from_attributes = True

class BillBase(BaseModel):
    customer_email: EmailStr
    paid_amount: float

class BillCreate(BillBase):
    items: List[BillItemCreate]

class Bill(BillBase):
    id: int
    total_amount: float
    created_at: datetime
    items: List[BillItem]
    
    class Config:
        from_attributes = True

class DenominationBase(BaseModel):
    value: float
    count: int

class DenominationCreate(DenominationBase):
    pass

class Denomination(DenominationBase):
    id: int
    
    class Config:
        from_attributes = True