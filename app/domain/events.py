from dataclasses import dataclass, field
from datetime import datetime

@dataclass(kw_only=True)
class DomainEvent:
    occurred_at: datetime = field(default_factory=datetime.utcnow)

@dataclass(kw_only=True)
class ProductCreatedPendingVerification(DomainEvent):
    product_id: str
    name: str

@dataclass(kw_only=True)
class ProductVerificationCompleted(DomainEvent):
    product_id: str
    status: str
    reasons: list
