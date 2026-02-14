import pytest
import asyncio
from app.use_cases.create_product import CreateProductUseCase
from app.use_cases.verify_product import VerifyProductUseCase
from app.infrastructure.unit_of_work import UnitOfWork
from app.repositories.product_repository import ProductRepository, VerificationRepository
from app.domain.entities import Product, VerificationResult, ProductStatus
from app.infrastructure.event_dispatcher import DummyEventDispatcher

class MemoryProductRepository(ProductRepository):
    def __init__(self):
        self.products = {}
    async def save(self, product: Product):
        self.products[product.id] = product
        return product
    async def get_by_id(self, product_id: str):
        return self.products.get(product_id)

class MemoryVerificationRepository(VerificationRepository):
    def __init__(self):
        self.results = {}
    async def save_result(self, result: VerificationResult):
        self.results[result.product_id] = result
    async def get_result_by_product_id(self, product_id: str):
        return self.results.get(product_id)

class MemoryUnitOfWork(UnitOfWork):
    def __init__(self):
        self.product_repo = MemoryProductRepository()
        self.verification_repo = MemoryVerificationRepository()
        self.event_dispatcher = DummyEventDispatcher()
        self.committed = False

    async def commit(self):
        self.committed = True

    async def rollback(self):
        pass

@pytest.mark.asyncio
async def test_create_to_verify_flow():
    uow = MemoryUnitOfWork()
    create_uc = CreateProductUseCase(uow)
    verify_uc = VerifyProductUseCase(uow)

    # 1. Create Product
    product = await create_uc.execute(
        name="Test Product",
        category="Gadgets",
        price=100.0,
        currency="USD",
        stock_quantity=10,
        assets=["img1.png"]
    )
    
    assert product.status == ProductStatus.PENDING_VERIFICATION
    assert len(uow.event_dispatcher.events) == 1
    
    # 2. Verify Product
    updated_product, result = await verify_uc.execute(product.id)
    
    assert updated_product.status == ProductStatus.ACTIVE
    assert result.is_passed is True
    assert len(uow.event_dispatcher.events) == 2
    assert uow.event_dispatcher.events[1].status == "active"

@pytest.mark.asyncio
async def test_create_to_verify_fail_flow():
    uow = MemoryUnitOfWork()
    create_uc = CreateProductUseCase(uow)
    verify_uc = VerifyProductUseCase(uow)

    # 1. Create Invalid Product
    product = await create_uc.execute(
        name="Test Product",
        category="Gadgets",
        price=-10.0, # Negative price
        currency="USD",
        stock_quantity=10,
        assets=["img1.png"]
    )
    
    # 2. Verify Product
    updated_product, result = await verify_uc.execute(product.id)
    
    assert updated_product.status == ProductStatus.REJECTED
    assert result.is_passed is False
    assert "Price must be greater than 0" in result.reasons
