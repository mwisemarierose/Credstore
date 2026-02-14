from abc import ABC, abstractmethod
from typing import Optional, List
from ..domain.entities import Product, VerificationResult
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from ..infrastructure.models import ProductDB
from motor.motor_asyncio import AsyncIOMotorDatabase
import json

class ProductRepository(ABC):
    @abstractmethod
    async def save(self, product: Product) -> Product:
        pass

    @abstractmethod
    async def get_by_id(self, product_id: str) -> Optional[Product]:
        pass

class MySQLProductRepository(ProductRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def save(self, product: Product) -> Product:
        db_product = ProductDB(
            id=product.id,
            name=product.name,
            category=product.category,
            price=product.price,
            currency=product.currency,
            stock_quantity=product.stock_quantity,
            status=product.status,
            assets=",".join(product.assets),
            created_at=product.created_at,
            updated_at=product.updated_at
        )
        await self.session.merge(db_product)
        return product

    async def get_by_id(self, product_id: str) -> Optional[Product]:
        result = await self.session.execute(select(ProductDB).where(ProductDB.id == product_id))
        db_product = result.scalar_one_or_none()
        if not db_product:
            return None
        
        return Product(
            id=db_product.id,
            name=db_product.name,
            category=db_product.category,
            price=db_product.price,
            currency=db_product.currency,
            stock_quantity=db_product.stock_quantity,
            status=db_product.status,
            assets=db_product.assets.split(",") if db_product.assets else [],
            created_at=db_product.created_at,
            updated_at=db_product.updated_at
        )

class VerificationRepository(ABC):
    @abstractmethod
    async def save_result(self, result: VerificationResult):
        pass

    @abstractmethod
    async def get_result_by_product_id(self, product_id: str) -> Optional[VerificationResult]:
        pass

class MongoVerificationRepository(VerificationRepository):
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db["verifications"]

    async def save_result(self, result: VerificationResult):
        doc = {
            "product_id": result.product_id,
            "checks": result.checks,
            "reasons": result.reasons,
            "is_passed": result.is_passed,
            "verified_at": result.verified_at
        }
        await self.collection.update_one(
            {"product_id": result.product_id},
            {"$set": doc},
            upsert=True
        )

    async def get_result_by_product_id(self, product_id: str) -> Optional[VerificationResult]:
        doc = await self.collection.find_one({"product_id": product_id})
        if not doc:
            return None
        return VerificationResult(
            product_id=doc["product_id"],
            checks=doc["checks"],
            reasons=doc["reasons"],
            is_passed=doc["is_passed"],
            verified_at=doc["verified_at"]
        )

class MockVerificationRepository(VerificationRepository):
    def __init__(self, storage: dict):
        self.storage = storage

    async def save_result(self, result: VerificationResult):
        self.storage[result.product_id] = result

    async def get_result_by_product_id(self, product_id: str) -> Optional[VerificationResult]:
        return self.storage.get(product_id)
