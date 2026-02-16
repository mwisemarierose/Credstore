from fastapi import FastAPI
from .api.v1.products import router as products_router
from .infrastructure.database import engine, Base

app = FastAPI(title="Product Verification API")

@app.on_event("startup")
async def startup():
    # In a real app, you'd use migrations (Alembic)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(products_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Product Verification API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
