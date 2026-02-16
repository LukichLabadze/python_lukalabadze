from pydantic import BaseModel, Field
from datetime import date
from typing import List

class FlowerCreate(BaseModel):
    species: str
    id: str
    cutting_date: date
    quality: str
    price: float

class FlowerOut(FlowerCreate):
    pass

class InvoiceCreate(BaseModel):
    customer_name: str
    id: str
    sales_date: date
    bouquet_flower_ids: List[str] = Field(default_factory=list)

class InvoiceUpdate(BaseModel):
    customer_name: str
    sales_date: date
    bouquet_flower_ids: List[str] = Field(default_factory=list)

class InvoiceOut(BaseModel):
    customer_name: str
    id: str
    sales_date: date
    bouquet_flower_ids: List[str]
    sales_price: float