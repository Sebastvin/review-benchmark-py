from dataclasses import dataclass, field
from datetime import datetime


@dataclass(slots=True)
class Event:
    id: str
    timestamp: datetime = field(default_factory=datetime.utcnow)
