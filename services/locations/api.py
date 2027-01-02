import json
from datetime import timedelta
from uuid import UUID
from zoneinfo import ZoneInfo

from fastapi import APIRouter, Request
from redis import RedisError
from sqlalchemy import select
from sqlalchemy.orm import Session

from services.common import DB, Problem
from services.locations.models import Site
from services.student.api import User

router = APIRouter()


def metadata(db, cache, site_id, version):
    key = f"locker:site:{site_id}:{version}"
    try:
        value = json.loads(cache.get(key) or "null")
        if isinstance(value, dict) and all(
            isinstance(value.get(k), str) for k in ("name", "address")
        ):
            return {"name": value["name"], "address": value["address"]}
    except (RedisError, ValueError):
        pass
    site = db.get(Site, site_id)
    value = {"name": site.name, "address": site.address}
    try:
        cache.setex(key, 60, json.dumps(value))
    except RedisError:
        pass
    return value


@router.get("/locations", operation_id="listLocations")
def directory(request: Request, db: DB, user: User):
    allowed = (
        select(Site.id, Site.version)
        .where(Site.active, Site.id.in_(user.sites))
        .order_by(Site.name)
    )
    return {
        "items": [
            {
                "locationId": site,
                "status": "ACTIVE",
                **metadata(db, request.app.state.cache, site, version),
            }
            for site, version in db.execute(allowed)
        ]
    }


def site_for_booking(db: Session, site_id: UUID, *, lock=False):
    stmt = select(Site).where(Site.id == site_id, Site.active)
    site = db.scalar(stmt.with_for_update() if lock else stmt)
    if site is None:
        raise Problem(404, "NOT_FOUND")
    return site


def check_hours(site, start, end):
    zone = ZoneInfo(site.timezone)
    first, last = start.astimezone(zone), (end - timedelta(microseconds=1)).astimezone(zone)
    day = first.date()
    while day <= last.date():
        low = first.hour * 60 + first.minute if day == first.date() else 0
        high = last.hour * 60 + last.minute if day == last.date() else 1439
        if day in site.holidays or low < site.opens or high >= site.closes:
            raise Problem(422, "INVALID_RESERVATION_INTERVAL")
        day += timedelta(days=1)
