import os
from datetime import UTC, datetime, timedelta
from uuid import uuid4

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

from services.main import create_app
from services.seed import seed


@pytest.fixture(scope="session")
def database():
    """Only migrate, reset and drop a new randomly named test database."""
    admin = create_engine(os.environ["DATABASE_URL"], isolation_level="AUTOCOMMIT")
    name = "locker_test_" + uuid4().hex
    with admin.connect() as conn:
        conn.execute(text(f"CREATE DATABASE {name}"))
    url = admin.url.set(database=name)
    engine = create_engine(url)
    try:
        with pytest.MonkeyPatch.context() as patch:
            patch.setenv("DATABASE_URL", url.render_as_string(hide_password=False))
            patch.setenv("DEMO_MODE", "1")
            config = Config("alembic.ini")
            command.upgrade(config, "head")
            command.downgrade(config, "base")
            command.upgrade(config, "head")
            command.check(config)
            with Session(engine) as db, db.begin():
                seed(db, "test-pass")
                seed(db, "test-pass")
            yield engine
    finally:
        engine.dispose()
        with admin.connect() as conn:
            conn.execute(text(f"DROP DATABASE {name} WITH (FORCE)"))
        admin.dispose()


@pytest.fixture(scope="session")
def client(database):
    with TestClient(create_app()) as api:
        yield api


@pytest.fixture(scope="session")
def tokens(client):
    def login(name):
        response = client.post("/demo/login", json={"username": name, "password": "test-pass"})
        return {"Authorization": "Bearer " + response.json()["access_token"]}

    return {name: login(name) for name in ("sara", "ali", "operator")}


@pytest.fixture(autouse=True)
def reset(database):
    with database.begin() as conn:
        conn.execute(text("TRUNCATE receipts,events,commitments,assignments,bookings"))
        conn.execute(text("UPDATE policies SET minimum=60, maximum=1440, step=30"))
        conn.execute(text("UPDATE sites SET active=true, holidays='{}', version=1"))
        conn.execute(text("UPDATE accounts SET enabled=true"))
        conn.execute(text("DELETE FROM lockers WHERE number LIKE 'Race%'"))
        conn.execute(
            text("""UPDATE lockers SET released=number NOT LIKE '%05',
           occupancy=CASE WHEN number LIKE '%05' THEN 'UNKNOWN' ELSE 'EMPTY' END,
           operational=CASE WHEN number LIKE '%06' THEN 'MAINTENANCE' ELSE 'ACTIVE' END""")
        )


@pytest.fixture
def sites(client, tokens):
    return [
        s["locationId"] for s in client.get("/locations", headers=tokens["sara"]).json()["items"]
    ]


@pytest.fixture
def body(sites):
    return {
        "locationId": sites[0],
        "startAt": (datetime.now(UTC) + timedelta(hours=2)).isoformat(),
        "duration": "PT90M",
    }


@pytest.fixture
def book(client, tokens):
    def submit(data, name="sara", key=None):
        headers = tokens[name] | {"Idempotency-Key": key or str(uuid4())}
        return client.post("/reservations", headers=headers, json=data)

    return submit
