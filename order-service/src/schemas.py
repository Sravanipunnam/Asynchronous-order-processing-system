from pydantic import BaseModel, UUID4, Field
from typing import List

class Item(BaseModel):
    product_id: str
    quantity: int = Field(gt=0)

class OrderRequest(BaseModel):
    customer_id: UUID4
    items: List[Item]
