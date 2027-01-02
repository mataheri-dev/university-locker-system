from uuid import uuid4

from sqlalchemy import exists, func, select
from sqlalchemy.dialects.postgresql import Range

from services.allocation.models import Assignment, Commitment
from services.common import Problem
from services.locations.models import Locker


def eligible(site_id, slot):
    conflict = exists().where(Assignment.locker_id == Locker.id, Assignment.slot.overlaps(slot))
    return select(Locker).where(
        Locker.site_id == site_id,
        Locker.operational == "ACTIVE",
        Locker.occupancy == "EMPTY",
        Locker.released,
        ~conflict,
    )


def capacity(db, site_id, slot):
    return db.scalar(select(func.count()).select_from(eligible(site_id, slot).subquery()))


def choose(db, student_id, site_id, slot):
    if db.scalar(
        select(exists().where(Commitment.student_id == student_id, Commitment.slot.overlaps(slot)))
    ):
        raise Problem(409, "STUDENT_RESERVATION_CONFLICT")
    # All inventory writers take the site guard first. Never skip locked candidates.
    locker = db.scalar(eligible(site_id, slot).order_by(Locker.id).limit(1).with_for_update())
    if not locker:
        raise Problem(409, "NO_LOCKER_AVAILABLE")
    return locker


def claim(db, booking, locker, slot):
    db.add(Commitment(booking_id=booking.id, student_id=booking.student_id, slot=slot))
    assignment = Assignment(
        id=uuid4(), booking_id=booking.id, locker_id=locker.id, number=locker.number, slot=slot
    )
    db.add(assignment)
    return assignment


def withdraw(db, booking_id):
    from sqlalchemy import delete

    db.execute(delete(Commitment).where(Commitment.booking_id == booking_id))
    # Keep the assignment history. An empty range blocks no future interval.
    db.query(Assignment).filter_by(booking_id=booking_id).update({"slot": Range(empty=True)})
