from datetime import UTC, datetime
from uuid import UUID, uuid4

from sqlalchemy import DateTime
from sqlalchemy.orm import Mapped, mapped_column

from services.common import Base


class Event(Base):
    __tablename__ = "events"
    id: Mapped[UUID] = mapped_column(primary_key=True)
    actor: Mapped[UUID]
    booking_id: Mapped[UUID]
    action: Mapped[str]
    recorded_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))


def record(db, actor, booking_id, action):
    db.add(
        Event(
            id=uuid4(),
            actor=actor,
            booking_id=booking_id,
            action=action,
            recorded_at=datetime.now(UTC),
        )
    )
