import json
import logging
from datetime import datetime
from pathlib import Path
from uuid import UUID, uuid4

import pytest
import yaml
from jsonschema import Draft202012Validator, FormatChecker
from sqlalchemy import text

from services import audit
from services.main import create_app
from services.reservations import api


def check_contract(response, schema):
    spec = yaml.safe_load(Path("docs/specifications/openapi.yaml").read_text(encoding="utf-8"))
    wrapper = {"components": spec["components"], "$ref": "#/components/schemas/" + schema}
    Draft202012Validator(wrapper, format_checker=FormatChecker()).validate(response.json())


def available(client, headers, body):
    params = body.copy()
    site_id = params.pop("locationId")
    return client.get(f"/locations/{site_id}/availability", headers=headers, params=params)


def test_contract_routes_and_demo_gate(monkeypatch, client):
    spec = yaml.safe_load(Path("docs/specifications/openapi.yaml").read_text(encoding="utf-8"))
    deployed = client.get("/openapi.json").json()["paths"]
    live = {
        (path, verb)
        for path, ops in spec["paths"].items()
        for verb, op in ops.items()
        if op["x-status"] == "implemented"
    }
    assert len(live) == 6
    for path, verb in live:
        assert deployed[path][verb]["operationId"] == spec["paths"][path][verb]["operationId"]
    monkeypatch.delenv("DEMO_MODE")
    assert "/demo/login" not in create_app().openapi()["paths"]


def test_identity_and_scope(client, tokens, body, book, database, sites):
    assert client.get("/locations").status_code == 401
    assert (
        client.post("/demo/login", json={"username": "sara", "password": "bad"}).status_code == 401
    )
    assert client.get("/me", headers=tokens["sara"]).json()["role"] == "Student"
    assert len(client.get("/locations", headers=tokens["operator"]).json()["items"]) == 1
    assert book(body, "operator").status_code == 403
    assert available(client, tokens["operator"], body | {"locationId": sites[1]}).status_code == 403
    with database.begin() as conn:
        conn.execute(text("UPDATE accounts SET enabled=false WHERE name='sara'"))
    assert book(body).status_code == 401


def test_cache_holds_no_inventory(client, tokens, sites, database, body):
    cache = client.app.state.cache
    key = f"locker:site:{sites[0]}:1"
    assert set(json.loads(cache.get(key))) == {"name", "address"}
    with database.begin() as conn:
        conn.execute(text("UPDATE sites SET active=false"))
    assert client.get("/locations", headers=tokens["sara"]).json() == {"items": []}
    assert available(client, tokens["sara"], body).status_code == 404


def test_capacity_and_policy_failure(client, tokens, body, book, database):
    result = available(client, tokens["sara"], body)
    check_contract(result, "AvailabilityResponse")
    assert result.json()["availableLockerCount"] == 4
    first = book(body)
    assert first.status_code == 201
    check_contract(first, "Reservation")
    assert available(client, tokens["sara"], body).json()["availableLockerCount"] == 3
    with database.begin() as conn:
        conn.execute(text("UPDATE policies SET step=NULL"))
    for error in [available(client, tokens["sara"], body), book(body, "ali")]:
        assert error.status_code == 500
        assert error.json()["code"] == "RESERVATION_POLICY_UNAVAILABLE"
        check_contract(error, "Problem")
    assert len(client.get("/reservations", headers=tokens["sara"]).json()["items"]) == 1


@pytest.mark.parametrize(
    ("changes", "status"),
    [
        ({"lockerNumber": "L-01"}, 400),
        ({"lockerId": str(uuid4())}, 400),
        ({"studentId": str(uuid4())}, 400),
        ({"duration": "PT75M"}, 422),
        ({"startAt": "2028-01-01T10:00:00"}, 400),
        ({"startAt": "2020-01-01T10:00:00Z", "duration": "PT1H"}, 422),
    ],
)
def test_bad_request(book, body, changes, status):
    response = book(body | changes)
    assert response.status_code == status
    assert response.headers["content-type"] == "application/problem+json"


def test_replay_owner_history_cancellation(client, tokens, book, body, database):
    first = book(body, key="one").json()
    assert book(body, key="one").json() == first
    assert book(body | {"duration": "PT2H"}, key="one").json()["code"] == "RETRY_KEY_CONFLICT"
    assert book(body, "ali", "one").json()["assignedLocker"] != first["assignedLocker"]
    path = "/reservations/" + first["reservationId"]
    assert client.get(path, headers=tokens["ali"]).status_code == 404
    assert client.post(path + "/cancellation", headers=tokens["ali"]).status_code == 404
    assert client.get(path, headers=tokens["sara"]).status_code == 200
    assert client.get(path, headers=tokens["operator"]).status_code == 200
    with database.begin() as conn:
        conn.execute(
            text("UPDATE lockers SET occupancy='OCCUPIED' WHERE id=:id"),
            {"id": first["assignedLocker"]["lockerId"]},
        )
    response = client.post(path + "/cancellation", headers=tokens["sara"])
    assert response.json()["status"] == "CANCELLED"
    assert available(client, tokens["sara"], body).json()["availableLockerCount"] == 2
    assert client.get("/reservations?status=CANCELLED", headers=tokens["sara"]).json()["items"] == [
        response.json()
    ]
    assert (
        client.get("/reservations?status=CONFIRMED", headers=tokens["sara"]).json()["items"] == []
    )


def test_cutoff_and_adjacent_slot(client, tokens, body, book, monkeypatch):
    first = book(body).json()
    assert book(body | {"startAt": first["endAt"]}).status_code == 201
    monkeypatch.setattr(api, "now", lambda: datetime.fromisoformat(body["startAt"]))
    path = "/reservations/" + first["reservationId"] + "/cancellation"
    assert client.post(path, headers=tokens["sara"]).status_code == 409


def test_eligibility_independent_of_directory(client, body, book, tokens, database):
    with database.begin() as conn:
        conn.execute(text("UPDATE lockers SET released=false WHERE number in ('L-01','L-02')"))
        conn.execute(text("UPDATE lockers SET operational='INACTIVE' WHERE number='L-03'"))
        conn.execute(text("UPDATE lockers SET occupancy='OCCUPIED' WHERE number='L-04'"))
        conn.execute(text("UPDATE sites SET version=2"))
    assert available(client, tokens["sara"], body).json()["availableLockerCount"] == 0
    assert book(body).json()["code"] == "NO_LOCKER_AVAILABLE"


def test_rollback_on_event_failure(book, body, database, monkeypatch):
    def broken(*args):
        raise RuntimeError("sensitive")

    with monkeypatch.context() as patch:
        patch.setattr(audit, "record", broken)
        error = book(body, key="rollback")
        assert error.status_code == 500 and "sensitive" not in error.text
    with database.connect() as conn:
        for table in ("bookings", "events", "receipts", "commitments", "assignments"):
            assert conn.scalar(text(f"SELECT count(*) FROM {table}")) == 0
    assert book(body, key="rollback").status_code == 201


def test_metrics_logs_and_health(client, caplog):
    cid = str(uuid4())
    with caplog.at_level(logging.INFO, logger="locker"):
        response = client.get(
            "/locations", headers={"X-Correlation-ID": cid, "Authorization": "Bearer private-value"}
        )
    assert response.headers["X-Correlation-ID"] == cid
    assert response.status_code == 401
    assert any(getattr(r, "fields", {}).get("correlation_id") == cid for r in caplog.records)
    assert "private-value" not in caplog.text
    assert "locker_requests_total" in client.get("/metrics").text
    response = client.get("/health")
    assert UUID(response.headers["X-Correlation-ID"])
    assert response.json() == {"database": "up", "cache": "up"}
