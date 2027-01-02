from datetime import datetime
from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.dialects.postgresql import TSTZRANGE, ExcludeConstraint, Range
from sqlalchemy.orm import Mapped, mapped_column

from services.common import Base


class Commitment(Base):
    __tablename__ = "commitments"
    __table_args__ = (
        ExcludeConstraint(("student_id", "="), ("slot", "&&"), name="student_overlap"),
    )
    booking_id: Mapped[UUID] = mapped_column(ForeignKey("bookings.id"), primary_key=True)
    student_id: Mapped[UUID] = mapped_column(ForeignKey("accounts.id"))
    slot: Mapped[Range[datetime]] = mapped_column(TSTZRANGE)


class Assignment(Base):
    __tablename__ = "assignments"
    __table_args__ = (ExcludeConstraint(("locker_id", "="), ("slot", "&&"), name="locker_overlap"),)
    id: Mapped[UUID] = mapped_column(primary_key=True)
    booking_id: Mapped[UUID] = mapped_column(ForeignKey("bookings.id"), unique=True)
    locker_id: Mapped[UUID] = mapped_column(ForeignKey("lockers.id"))
    number: Mapped[str]
    slot: Mapped[Range[datetime]] = mapped_column(TSTZRANGE)
