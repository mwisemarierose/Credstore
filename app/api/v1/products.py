from fastapi import APIRouter, Depends, HTTPException
from ...infrastructure.unit_of_work import MySQLUnitOfWork, UnitOfWork
from ...infrastructure.event_dispatcher import DummyEventDispatcher, EventDispatcher
from ...use_cases.create_product import CreateProductUseCase
from ...use_cases.verify_product import VerifyProductUseCase
from ...use_cases.get_product import GetProductUseCase
from ..schemas import ProductCreate, ProductResponse, ProductWithVerificationResponse, VerifyResponse

router = APIRouter(prefix="/products", tags=["products"])

# DI Wiring for Use Cases
async def get_dispatcher() -> EventDispatcher:
    # In a real app, this would be a singleton or from a container
    if not hasattr(get_dispatcher, "_instance"):
        get_dispatcher._instance = DummyEventDispatcher()
    return get_dispatcher._instance

async def get_uow(dispatcher: EventDispatcher = Depends(get_dispatcher)) -> UnitOfWork:
    return MySQLUnitOfWork(dispatcher)

@router.post("", response_model=ProductResponse)
async def create_product(
    data: ProductCreate, 
    uow: UnitOfWork = Depends(get_uow)
):
    use_case = CreateProductUseCase(uow)
    return await use_case.execute(
        name=data.name,
        category=data.category,
        price=data.price,
        currency=data.currency,
        stock_quantity=data.stock_quantity,
        assets=data.assets
    )

@router.post("/{product_id}/verify", response_model=VerifyResponse)
async def verify_product(
    product_id: str, 
    uow: UnitOfWork = Depends(get_uow)
):
    use_case = VerifyProductUseCase(uow)
    try:
        product, result = await use_case.execute(product_id)
        return {"product": product, "verification": result}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{product_id}", response_model=ProductWithVerificationResponse)
async def get_product(
    product_id: str, 
    uow: UnitOfWork = Depends(get_uow)
):
    use_case = GetProductUseCase(uow)
    try:
        product, verification = await use_case.execute(product_id)
        return {"product": product, "verification": verification}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
