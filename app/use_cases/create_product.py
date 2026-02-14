from ..infrastructure.unit_of_work import UnitOfWork
from ..domain.entities import Product
from ..domain.events import ProductCreatedPendingVerification
import uuid

class CreateProductUseCase:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    async def execute(self, name: str, category: str, price: float, currency: str, stock_quantity: int, assets: list) -> Product:
        async with self.uow:
            product = Product(
                id=str(uuid.uuid4()),
                name=name,
                category=category,
                price=price,
                currency=currency,
                stock_quantity=stock_quantity,
                assets=assets
            )
            await self.uow.product_repo.save(product)
            
            event = ProductCreatedPendingVerification(
                product_id=product.id,
                name=product.name
            )
            await self.uow.event_dispatcher.dispatch(event)
            
            return product
