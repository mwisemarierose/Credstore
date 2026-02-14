from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import List, Optional

class ProductStatus(str, Enum):
    PENDING_VERIFICATION = "pending_verification"
    ACTIVE = "active"
    REJECTED = "rejected"

@dataclass
class Product:
    id: str
    name: str
    category: str
    price: float
    currency: str
    stock_quantity: int
    assets: List[str]
    status: ProductStatus = ProductStatus.PENDING_VERIFICATION
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def activate(self):
        if self.status != ProductStatus.PENDING_VERIFICATION:
            raise ValueError(f"Cannot activate product in {self.status} status")
        self.status = ProductStatus.ACTIVE
        self.updated_at = datetime.utcnow()

    def reject(self):
        if self.status != ProductStatus.PENDING_VERIFICATION:
            raise ValueError(f"Cannot reject product in {self.status} status")
        self.status = ProductStatus.REJECTED
        self.updated_at = datetime.utcnow()

@dataclass
class VerificationResult:
    product_id: str
    checks: dict
    reasons: List[str]
    is_passed: bool
    verified_at: datetime = field(default_factory=datetime.utcnow)
