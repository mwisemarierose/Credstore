from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from motor.motor_asyncio import AsyncIOMotorClient
from .config import settings

# Database Setup
if settings.USE_MOCK_STORAGE:
    # Use SQLite in-memory for DB
    engine = create_async_engine("sqlite+aiosqlite:///:memory:", echo=True)
else:
    engine = create_async_engine(settings.MYSQL_URL, echo=True)

AsyncSessionLocal = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)
Base = declarative_base()

# MongoDB Setup
if settings.USE_MOCK_STORAGE:
    mongo_db = None # Will be handled by UoW
else:
    mongo_client = AsyncIOMotorClient(settings.MONGODB_URL)
    mongo_db = mongo_client[settings.MONGODB_DB_NAME]

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

def get_mongo_db():
    return mongo_db
