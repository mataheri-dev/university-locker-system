import hashlib
from datetime import UTC, datetime
from typing import Annotated, Literal
from uuid import UUID, uuid4

from fastapi import APIRouter, Header, Query
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.dialects.postgresql import Range, insert
from sqlalchemy.exc import DBAPIError

from services import audit
from services.allocation import claims
from services.allocation.models import Assignment
from services.common import DB, Problem
from services.locations.api import check_hours, site_for_booking
from services.reservations.models import ActivePolicy, Booking, Policy, Receipt
from services.reservations.notifications import present
from services.reservations.policy import interval
from services.student.api import User, resolve

router = APIRouter()
Status = Literal[
    "CONFIRMED", "PENDING_RESOLUTION", "ACTIVE", "EXPIRED", "COMPLETED", "CANCELLED", "NO_SHOW"
]


class Window(BaseModel):
    model_config = ConfigDict(extra="forbid")
    startAt: str = Field(max_length=40)
    duration: str = Field(max_length=64)


class RequestBooking(Window):
    locationId: UUID
    note: str = Field(default="", max_length=500)


class Cancellation(BaseModel):
    model_config = ConfigDict(extra="forbid")
    reason: str = Field(default="", max_length=500)


def now():
    return datetime.now(UTC)


def validate(db, site_id, window, *, lock=False):
    stmt = select(Policy).join(ActivePolicy).where(ActivePolicy.id == 1)
    policy = db.scalar(stmt.with_for_update(read=True) if lock else stmt)
    site = site_for_booking(db, site_id, lock=lock)
    start, end = interval(window.startAt, window.duration, policy, now())
    check_hours(site, start, end)
    return Range(start, end), policy.version


@router.get("/locations/{locationId}/availability", operation_id="getLocationAvailability")
def availability(locationId: UUID, window: Annotated[Window, Query()], db: DB, user: User):
    user.require_site(locationId)
    slot, _ = validate(db, locationId, window)
    return {
        "locationId": locationId,
        "startAt": slot.lower,
        "endAt": slot.upper,
        "availableLockerCount": claims.capacity(db, locationId, slot),
    }


def reserve(db, subject, body, key):
    fingerprint = hashlib.sha256(body.model_dump_json().encode()).hexdigest()
    identity = {"actor": subject, "operation": "createReservation", "key": key}
    db.execute(
        insert(Receipt)
        .values(id=uuid4(), fingerprint=fingerprint, **identity)
        .on_conflict_do_nothing()
    )
    receipt = db.scalar(select(Receipt).filter_by(**identity).with_for_update())
    current = resolve(db, subject, lock=True)
    current.require_student()
    current.require_site(body.locationId)
    if receipt.fingerprint != fingerprint:
        raise Problem(409, "RETRY_KEY_CONFLICT")
    if receipt.response is not None:
        return receipt.response
    slot, version = validate(db, body.locationId, body, lock=True)
    locker = claims.choose(db, subject, body.locationId, slot)
    booking = Booking(
        id=uuid4(),
        student_id=subject,
        site_id=body.locationId,
        start_at=slot.lower,
        end_at=slot.upper,
        version=version,
        status="CONFIRMED",
        note=body.note,
    )
    db.add(booking)
    db.flush()
    assigned = claims.claim(db, booking, locker, slot)
    audit.record(db, subject, booking.id, "CONFIRMED")
    receipt.response = present(booking, assigned)
    return receipt.response


@router.post("/reservations", status_code=201, operation_id="createReservation")
def create(
    body: RequestBooking,
    db: DB,
    user: User,
    idempotency_key: Annotated[str, Header(min_length=1, max_length=200)],
):
    user.require_student()
    user.require_site(body.locationId)
    if not idempotency_key.strip():
        raise Problem(400, "INVALID_REQUEST")
    for attempt in range(3):
        try:
            result = reserve(db, user.id, body, idempotency_key)
            db.commit()
            return result
        except DBAPIError as exc:
            db.rollback()
            if exc.orig.sqlstate not in {"23P01", "40P01", "40001"}:
                raise
            if attempt == 2:
                raise Problem(409, "RESERVATION_CONFLICT") from None


def schedule():
    return select(Booking, Assignment).join(Assignment)


@router.get("/reservations", operation_id="listOwnReservations")
def own(db: DB, user: User, status: Status | None = None):
    user.require_student()
    query = schedule().where(Booking.student_id == user.id, Booking.site_id.in_(user.sites))
    if status:
        query = query.where(Booking.status == status)
    return {"items": [present(*row) for row in db.execute(query.order_by(Booking.start_at.desc()))]}


def lookup(db, principal, reservation_id, *, lock=False):
    query = schedule().where(Booking.id == reservation_id, Booking.site_id.in_(principal.sites))
    if principal.role == "Student":
        query = query.where(Booking.student_id == principal.id)
    row = db.execute(
        query.with_for_update().execution_options(populate_existing=True) if lock else query
    ).one_or_none()
    if not row:
        raise Problem(404, "NOT_FOUND")
    return row


@router.get("/reservations/{reservationId}", operation_id="getReservation")
def detail(reservationId: UUID, db: DB, user: User):
    booking, assignment = lookup(db, user, reservationId)
    if user.role != "Student":
        audit.record(db, user.id, booking.id, "STAFF_VIEW")
        db.commit()
    return present(booking, assignment)


@router.post(
    "/reservations/{reservationId}/cancellation", operation_id="requestReservationCancellation"
)
def cancel(reservationId: UUID, db: DB, user: User, body: Cancellation | None = None):
    current = resolve(db, user.id, lock=True)
    current.require_student()
    booking, assigned = lookup(db, current, reservationId)
    site_for_booking(db, booking.site_id, lock=True)
    booking, assigned = lookup(db, current, reservationId, lock=True)
    if booking.status != "CONFIRMED" or now() >= booking.start_at:
        raise Problem(409, "RESERVATION_NOT_CANCELLABLE")
    booking.status = "CANCELLED"
    claims.withdraw(db, reservationId)
    audit.record(db, user.id, booking.id, "STUDENT_REQUEST")
    result = present(booking, assigned)
    db.commit()
    return result
