from datetime import date
from uuid import UUID

from sqlalchemy import ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import Date

from services.common import Base


class Site(Base):
    __tablename__ = "sites"
    id: Mapped[UUID] = mapped_column(primary_key=True)
    name: Mapped[str]
    address: Mapped[str]
    version: Mapped[int]
    active: Mapped[bool]
    timezone: Mapped[str]
    opens: Mapped[int]
    closes: Mapped[int]
    holidays: Mapped[list[date]] = mapped_column(ARRAY(Date))


class Locker(Base):
    __tablename__ = "lockers"
    __table_args__ = (UniqueConstraint("site_id", "number"),)
    id: Mapped[UUID] = mapped_column(primary_key=True)
    site_id: Mapped[UUID] = mapped_column(ForeignKey("sites.id"))
    number: Mapped[str]
    operational: Mapped[str]
    occupancy: Mapped[str]
    released: Mapped[bool]
