import re
from datetime import UTC, datetime, timedelta

from services.common import Problem

# Fixed-length ISO day/time units. Months and years have no fixed minute count.
DURATION = re.compile(r"P(?:([0-9]+)D)?(?:T(?:([0-9]+)H)?(?:([0-9]+)M)?(?:([0-9]+)S)?)?")


def interval(start_text, duration, policy, now):
    if (
        not policy
        or not policy.version
        or policy.step != 30
        or policy.minimum is None
        or policy.maximum is None
        or not 60 <= policy.minimum <= policy.maximum <= 1440
        or policy.minimum % 30
        or policy.maximum % 30
    ):
        raise Problem(500, "RESERVATION_POLICY_UNAVAILABLE")
    try:
        if not re.fullmatch(
            r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{1,6})?(?:Z|[+-]\d\d:\d\d)", start_text
        ):
            raise ValueError
        start = datetime.fromisoformat(start_text).astimezone(UTC)
    except (ValueError, OverflowError):
        raise Problem(400, "INVALID_REQUEST") from None
    if not now <= start <= now + timedelta(days=7):
        raise Problem(422, "INVALID_RESERVATION_INTERVAL")
    match = DURATION.fullmatch(duration)
    if not match or duration.endswith("T") or duration == "P":
        raise Problem(400, "INVALID_REQUEST")
    days, hours, minutes, seconds = map(int, match.groups("0"))
    minutes += days * 1440 + hours * 60 + seconds // 60
    if seconds % 60 or minutes % 30 or not policy.minimum <= minutes <= policy.maximum:
        raise Problem(422, "RESERVATION_DURATION_OUT_OF_POLICY")
    return start, start + timedelta(minutes=minutes)
