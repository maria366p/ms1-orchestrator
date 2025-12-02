from pydantic import BaseModel
from typing import Any, List

class Stock(BaseModel):
    product_id: str
    quantity: int
    location: str

class Movement(BaseModel):
    date: str
    movement_type: str
    quantity: int

class ProductResponse(BaseModel):
    product_id: str
    stock: Any
    movements: List[Any]
