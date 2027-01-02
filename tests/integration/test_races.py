from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from threading import Barrier
from uuid import uuid4

import jwt
import pytest
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from services.locations.models import Locker
from services.student.models import Account, Grant


def race(*calls):
    gate = Barrier(len(calls))

    def run(call):
        gate.wait(timeout=10)
        return call()

    with ThreadPoolExecutor(max_workers=len(calls)) as pool:
        return list(pool.map(run, calls))


def test_last_locker(database, book, body):
    with database.begin() as conn:
        conn.execute(text("UPDATE lockers SET released=false WHERE number <> 'L-01'"))
    replies = race(lambda: book(body), lambda: book(body, "ali"))
    assert sorted(r.status_code for r in replies) == [201, 409]
    assert next(r.json()["code"] for r in replies if r.status_code == 409) == "NO_LOCKER_AVAILABLE"


def test_student_across_sites(book, body, sites):
    replies = race(lambda: book(body), lambda: book(body | {"locationId": sites[1]}))
    assert sorted(r.status_code for r in replies) == [201, 409]
    assert (
        next(r.json()["code"] for r in replies if r.status_code == 409)
        == "STUDENT_RESERVATION_CONFLICT"
    )


def test_same_retry_key_concurrently(book, body, database):
    replies = race(*[lambda: book(body, key="shared") for _ in range(5)])
    assert all(r.status_code == 201 for r in replies)
    assert len({r.json()["reservationId"] for r in replies}) == 1
    with database.connect() as conn:
        assert conn.scalar(text("SELECT count(*) FROM events")) == 1


def test_database_exclusions_even_if_application_guard_is_missed(book, body, database):
    assert book(body).status_code == 201
    assert book(body, "ali").status_code == 201
    for table, column in [("assignments", "locker_id"), ("commitments", "student_id")]:
        with pytest.raises(IntegrityError) as error, database.begin() as conn:
            conn.execute(
                text(f"UPDATE {table} SET {column}=(SELECT {column} FROM {table} LIMIT 1)")
            )
        assert error.value.orig.sqlstate == "23P01"


def test_200_students_50_lockers(database, client, body):
    # Exercise the real HTTP handler, transaction and PostgreSQL guards. Bypass
    # only password entry by issuing valid tokens for synthetic student rows.
    site = body["locationId"]
    actors = [uuid4() for _ in range(200)]
    with database.begin() as conn:
        conn.execute(
            Account.__table__.insert(),
            [
                {
                    "id": i,
                    "name": str(i),
                    "role": "Student",
                    "password_hash": "unused",
                    "enabled": True,
                }
                for i in actors
            ],
        )
        conn.execute(Grant.__table__.insert(), [{"account_id": i, "site_id": site} for i in actors])
        conn.execute(
            Locker.__table__.insert(),
            [
                {
                    "id": uuid4(),
                    "site_id": site,
                    "number": f"Race{i}",
                    "operational": "ACTIVE",
                    "occupancy": "EMPTY",
                    "released": True,
                }
                for i in range(46)
            ],
        )

    def attempt(actor):
        token = jwt.encode(
            {
                "iss": "locker-demo",
                "aud": "locker-api",
                "sub": str(actor),
                "exp": datetime.now(UTC) + timedelta(minutes=5),
            },
            client.app.state.secret,
            algorithm="HS256",
        )
        return client.post(
            "/reservations",
            json=body,
            headers={"Authorization": "Bearer " + token, "Idempotency-Key": str(actor)},
        )

    with ThreadPoolExecutor(max_workers=32) as pool:
        results = list(pool.map(attempt, actors))
    winners = [r.json()["assignedLocker"]["lockerId"] for r in results if r.status_code == 201]
    assert len(winners) == len(set(winners)) == 50
    assert (
        sum(r.status_code == 409 and r.json()["code"] == "NO_LOCKER_AVAILABLE" for r in results)
        == 150
    )
