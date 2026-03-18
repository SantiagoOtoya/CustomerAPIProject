from pydantic import BaseModel
from datetime import datetime

class Customer(BaseModel):
    id: int
    name: str
    email: str
    created_at: datetime

    class Config:
        orm_mode = True

class CreateCustomer(BaseModel):
    name: str
    email: str

class Purchase(BaseModel):
    id: int
    customer_id: int
    product_name: str
    amount: float
    purchase_date: datetime

    class Config:
        orm_mode = True

class CreatePurchase(BaseModel):
    customer_id: int
    product_name: str
    amount: float