import logging
from abc import ABC, abstractmethod
from typing import List
from ..domain.events import DomainEvent

logger = logging.getLogger(__name__)

class EventDispatcher(ABC):
    @abstractmethod
    async def dispatch(self, event: DomainEvent):
        pass

class DummyEventDispatcher(EventDispatcher):
    def __init__(self):
        self.events: List[DomainEvent] = []

    async def dispatch(self, event: DomainEvent):
        self.events.append(event)
        logger.info(f"Dispatched Domain Event: {event.__class__.__name__} - {event}")
        print(f"EVENT LOG: {event}")

    def get_dispatched_events(self) -> List[DomainEvent]:
        return self.events

    def clear(self):
        self.events = []
