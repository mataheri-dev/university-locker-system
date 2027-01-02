import json
import logging
from types import SimpleNamespace
from uuid import uuid4

import pytest
from redis import ConnectionError

from services.common import Problem
from services.locations.api import metadata
from services.observability import JsonFormatter
from services.reservations.notifications import present
from services.student.api import Principal


def test_directory_uses_only_public_data_even_if_cache_shape_changes():
    cache = SimpleNamespace(get=lambda key: '{"name":"Library","address":"North","lockers":[42]}')
    assert metadata(None, cache, uuid4(), 1) == {"name": "Library", "address": "North"}


def test_directory_survives_cache_adapter_failure():
    def offline(*args):
        raise ConnectionError

    cache = SimpleNamespace(get=offline, setex=offline)
    db = SimpleNamespace(get=lambda *args: SimpleNamespace(name="Hall", address="East"))
    assert metadata(db, cache, uuid4(), 2)["name"] == "Hall"


def test_staff_scope_does_not_make_staff_students():
    site = uuid4()
    staff = Principal(uuid4(), "operator", "Locker Operator", frozenset({site}))
    staff.require_site(site)
    with pytest.raises(Problem, match="FORBIDDEN"):
        staff.require_site(uuid4())
    with pytest.raises(Problem, match="FORBIDDEN"):
        staff.require_student()


def test_owner_confirmation_does_not_depend_on_site_or_provider_schema():
    from datetime import UTC, datetime

    stamp = datetime.now(UTC)
    booking = SimpleNamespace(
        id=uuid4(),
        student_id=uuid4(),
        site_id=uuid4(),
        start_at=stamp,
        end_at=stamp,
        version="1",
        status="CONFIRMED",
        note="private",
    )
    assignment = SimpleNamespace(id=uuid4(), locker_id=uuid4(), number="H-02", internal="secret")
    public = present(booking, assignment)
    assert public["assignedLocker"]["lockerNumber"] == "H-02"
    assert "private" not in str(public) and "secret" not in str(public)


def test_json_formatter_preserves_correlation():
    record = logging.makeLogRecord({"msg": "request", "fields": {"correlation_id": "test"}})
    assert json.loads(JsonFormatter().format(record))["correlation_id"] == "test"
