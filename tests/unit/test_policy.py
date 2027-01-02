from datetime import UTC, datetime, timedelta
from types import SimpleNamespace
from zoneinfo import ZoneInfo

import pytest

from services.common import Problem
from services.locations.api import check_hours
from services.reservations.policy import interval

NOW = datetime(2030, 3, 5, 10, 7, tzinfo=UTC)
POLICY = SimpleNamespace(minimum=60, maximum=1440, step=30, version="v1")


@pytest.mark.parametrize(
    ("duration", "length"), [("PT60M", 60), ("PT1H30M", 90), ("PT24H", 1440), ("P1D", 1440)]
)
@pytest.mark.parametrize("days", [0, 7])
def test_inclusive_start_and_duration(duration, length, days):
    start = NOW + timedelta(days=days)
    text = start.astimezone(ZoneInfo("Asia/Tehran")).isoformat()
    assert interval(text, duration, POLICY, NOW) == (start, start + timedelta(minutes=length))


@pytest.mark.parametrize("duration", ["PT0M", "PT30M", "PT45M", "PT75M", "PT1470M", "PT60M1S"])
def test_duration_limits(duration):
    with pytest.raises(Problem, match="RESERVATION_DURATION_OUT_OF_POLICY"):
        interval(NOW.isoformat(), duration, POLICY, NOW)


@pytest.mark.parametrize("seconds", [-1, 604801])
def test_outside_horizon(seconds):
    with pytest.raises(Problem, match="INVALID_RESERVATION_INTERVAL"):
        interval((NOW + timedelta(seconds=seconds)).isoformat(), "PT1H", POLICY, NOW)


def test_tighter_policy_does_not_change_default():
    tight = SimpleNamespace(minimum=90, maximum=120, step=30, version="v2")
    with pytest.raises(Problem, match="DURATION"):
        interval(NOW.isoformat(), "PT1H", tight, NOW)
    interval(NOW.isoformat(), "PT1H", POLICY, NOW)


@pytest.mark.parametrize(
    "bad", [{}, {"step": 10}, {"minimum": 61}, {"maximum": None}, {"minimum": 1500}]
)
def test_bad_policy_fails_closed(bad):
    policy = SimpleNamespace(**(vars(POLICY) | bad)) if bad else None
    with pytest.raises(Problem, match="RESERVATION_POLICY_UNAVAILABLE"):
        interval(NOW.isoformat(), "PT1H", policy, NOW)


def test_local_closing_and_holiday_at_midnight():
    site = SimpleNamespace(
        timezone="Asia/Tehran", opens=480, closes=1440, holidays=[NOW.date() + timedelta(days=1)]
    )
    midnight = NOW.replace(hour=20, minute=30)
    check_hours(site, NOW, midnight)
    with pytest.raises(Problem, match="INVALID_RESERVATION_INTERVAL"):
        check_hours(site, NOW, midnight + timedelta(seconds=1))
