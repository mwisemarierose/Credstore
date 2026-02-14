from sqlalchemy import Column, String, Float, Integer, DateTime, Enum as SQLEnum
from .database import Base
from ..domain.entities import ProductStatus
import uuid
from datetime import datetime

class ProductDB(Base):
    __tablename__ = "products"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(255), nullable=False)
    category = Column(String(255), nullable=False)
    price = Column(Float, nullable=False)
    currency = Column(String(10), nullable=False)
    stock_quantity = Column(Integer, nullable=False)
    status = Column(SQLEnum(ProductStatus), default=ProductStatus.PENDING_VERIFICATION)
    assets = Column(String(1000), nullable=False) # Store as comma-separated or JSON string
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
