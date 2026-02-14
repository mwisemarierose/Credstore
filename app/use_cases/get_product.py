from ..infrastructure.unit_of_work import UnitOfWork
from typing import Optional, Tuple
from ..domain.entities import Product, VerificationResult

class GetProductUseCase:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    async def execute(self, product_id: str) -> Tuple[Product, Optional[VerificationResult]]:
        async with self.uow:
            product = await self.uow.product_repo.get_by_id(product_id)
            if not product:
                raise ValueError("Product not found")
            
            verification = await self.uow.verification_repo.get_result_by_product_id(product_id)
            return product, verification
