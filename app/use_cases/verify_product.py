from ..infrastructure.unit_of_work import UnitOfWork
from ..services.verification_policy import VerificationPolicy
from ..domain.events import ProductVerificationCompleted
from ..domain.entities import ProductStatus

class VerifyProductUseCase:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    async def execute(self, product_id: str):
        async with self.uow:
            product = await self.uow.product_repo.get_by_id(product_id)
            if not product:
                raise ValueError("Product not found")

            if product.status != ProductStatus.PENDING_VERIFICATION:
                raise ValueError(f"Product is already {product.status}")

            result = VerificationPolicy.evaluate(product)
            
            if result.is_passed:
                product.activate()
            else:
                product.reject()

            await self.uow.product_repo.save(product)
            await self.uow.verification_repo.save_result(result)
            
            event = ProductVerificationCompleted(
                product_id=product.id,
                status=product.status.value,
                reasons=result.reasons
            )
            await self.uow.event_dispatcher.dispatch(event)
            
            return product, result
