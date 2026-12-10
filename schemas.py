"""Pydantic request/response models for the API."""
from pydantic import BaseModel, Field

class CustomerRequest(BaseModel):
    customer_name: str = Field(min_length=2, max_length=100)
    order_id: str = Field(min_length=3, max_length=40)
    message: str = Field(min_length=5, max_length=2000)

class ChatResponse(BaseModel):
    customer: str
    order_id: str
    answer: str
