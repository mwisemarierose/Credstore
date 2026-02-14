from abc import ABC, abstractmethod
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from .database import AsyncSessionLocal, get_mongo_db
from ..repositories.product_repository import ProductRepository, MySQLProductRepository, VerificationRepository, MongoVerificationRepository
from .event_dispatcher import EventDispatcher, DummyEventDispatcher
from .config import settings

class UnitOfWork(ABC):
    product_repo: ProductRepository
    verification_repo: VerificationRepository
    event_dispatcher: EventDispatcher

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            await self.rollback()
        else:
            await self.commit()

    @abstractmethod
    async def commit(self):
        pass

    @abstractmethod
    async def rollback(self):
        pass

class MySQLUnitOfWork(UnitOfWork):
    _mock_mongo = {} # Shared memory for mock mongo

    def __init__(self, dispatcher: EventDispatcher):
        self._session_factory = AsyncSessionLocal
        self._mongo_db = get_mongo_db()
        self.event_dispatcher = dispatcher
        self.use_mock = settings.USE_MOCK_STORAGE

    async def __aenter__(self):
        self.session = self._session_factory()
        self.product_repo = MySQLProductRepository(self.session)
        
        if self.use_mock:
            from ..repositories.product_repository import MockVerificationRepository
            self.verification_repo = MockVerificationRepository(self._mock_mongo)
        else:
            self.verification_repo = MongoVerificationRepository(self._mongo_db)
            
        return await super().__aenter__()

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await super().__aexit__(exc_type, exc_val, exc_tb)
        await self.session.close()

    async def commit(self):
        await self.session.commit()

    async def rollback(self):
        await self.session.rollback()
