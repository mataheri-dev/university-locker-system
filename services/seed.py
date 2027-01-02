"""Idempotently create synthetic development data. Never overwrite bookings or policy."""

import os
from uuid import UUID, uuid4

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from services.locations.models import Locker, Site
from services.student.api import passwords
from services.student.models import Account, Grant


def seed(db, password):
    if not password:
        raise ValueError("DEMO_PASSWORD is required")
    if db.get(Account, UUID(int=1)):
        return
    sites = [
        Site(
            id=UUID(int=i),
            name=name,
            address=address,
            version=1,
            active=True,
            timezone="Asia/Tehran",
            opens=0,
            closes=1440,
            holidays=[],
        )
        for i, (name, address) in enumerate(
            [
                ("Central Library", "Ground floor, north entrance"),
                ("Science Hall", "Level 1, east lobby"),
            ],
            11,
        )
    ]
    db.add_all(sites)
    users = [
        Account(id=UUID(int=i), name=name, role=role, password_hash=passwords.hash(password))
        for i, (name, role) in enumerate(
            [("sara", "Student"), ("ali", "Student"), ("operator", "Locker Operator")], 1
        )
    ]
    db.add_all(users)
    db.flush()
    for user in users:
        for site in sites if user.role == "Student" else sites[:1]:
            db.add(Grant(account_id=user.id, site_id=site.id))
    for site, prefix in zip(sites, ("L", "S"), strict=True):
        for i in range(1, 7):
            db.add(
                Locker(
                    id=uuid4(),
                    site_id=site.id,
                    number=f"{prefix}-{i:02}",
                    operational="MAINTENANCE" if i == 6 else "ACTIVE",
                    occupancy="UNKNOWN" if i == 5 else "EMPTY",
                    released=i != 5,
                )
            )


if __name__ == "__main__" and os.getenv("DEMO_MODE") == "1":
    with Session(create_engine(os.environ["DATABASE_URL"])) as session, session.begin():
        seed(session, os.environ["DEMO_PASSWORD"])
