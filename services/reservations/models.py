from datetime import datetime
from uuid import UUID

from sqlalchemy import DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from services.common import Base


class Policy(Base):
    __tablename__ = "policies"
    version: Mapped[str] = mapped_column(primary_key=True)
    minimum: Mapped[int | None]
    maximum: Mapped[int | None]
    step: Mapped[int | None]


class ActivePolicy(Base):
    __tablename__ = "active_policy"
    id: Mapped[int] = mapped_column(primary_key=True)
    version: Mapped[str] = mapped_column(ForeignKey("policies.version"))


class Booking(Base):
    __tablename__ = "bookings"
    id: Mapped[UUID] = mapped_column(primary_key=True)
    student_id: Mapped[UUID] = mapped_column(ForeignKey("accounts.id"))
    site_id: Mapped[UUID] = mapped_column(ForeignKey("sites.id"))
    start_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    end_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    status: Mapped[str]
    version: Mapped[str] = mapped_column(ForeignKey("policies.version"))
    note: Mapped[str | None]


class Receipt(Base):
    __tablename__ = "receipts"
    __table_args__ = (UniqueConstraint("actor", "operation", "key"),)
    id: Mapped[UUID] = mapped_column(primary_key=True)
    actor: Mapped[UUID]
    operation: Mapped[str]
    key: Mapped[str]
    fingerprint: Mapped[str]
    response: Mapped[dict | None] = mapped_column(JSONB)
