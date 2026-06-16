from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Container:
    container_id: str
    size: str  # 20ft or 40ft
    status: str
    current_location: str
    vessel_id: Optional[str] = None
    last_updated: Optional[datetime] = None

    @classmethod
    def from_row(cls, row):
        return cls(
            container_id=row[0],
            size=row[1],
            status=row[2],
            current_location=row[3],
            vessel_id=row[4],
            last_updated=row[5],
        )

    def to_dict(self):
        return {
            "container_id": self.container_id,
            "size": self.size,
            "status": self.status,
            "current_location": self.current_location,
            "vessel_id": self.vessel_id,
            "last_updated": self.last_updated.isoformat() if self.last_updated else None,
        }


@dataclass
class Movement:
    container_id: str
    from_location: str
    to_location: str
    moved_by: str = "system"
    timestamp: Optional[datetime] = None

    def to_dict(self):
        return {
            "container_id": self.container_id,
            "from": self.from_location,
            "to": self.to_location,
            "moved_by": self.moved_by,
            "timestamp": self.timestamp.isoformat() if self.timestamp else None,
        }
