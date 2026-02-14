from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime
from ..domain.entities import ProductStatus

class ProductCreate(BaseModel):
    name: str
    category: str
    price: float
    currency: str
    stock_quantity: int
    assets: List[str]

class ProductResponse(BaseModel):
    id: str
    name: str
    category: str
    price: float
    currency: str
    stock_quantity: int
    status: ProductStatus
    assets: List[str]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class VerificationResultSchema(BaseModel):
    product_id: str
    checks: Dict[str, bool]
    reasons: List[str]
    is_passed: bool
    verified_at: datetime

class ProductWithVerificationResponse(BaseModel):
    product: ProductResponse
    verification: Optional[VerificationResultSchema]

class VerifyResponse(BaseModel):
    product: ProductResponse
    verification: VerificationResultSchema
