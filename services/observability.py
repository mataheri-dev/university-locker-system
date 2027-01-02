import json
import logging
from datetime import UTC, datetime
from time import perf_counter
from uuid import UUID, uuid4

from fastapi.responses import JSONResponse, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

from services.common import Problem

log = logging.getLogger("locker")
requests = Counter("locker_requests", "Completed requests", ["method", "route", "status"])
latency = Histogram("locker_seconds", "Request latency in seconds", ["route"])


class JsonFormatter(logging.Formatter):
    def format(self, record):
        return json.dumps(
            {
                "timestamp": datetime.fromtimestamp(record.created, UTC).isoformat(),
                "level": record.levelname,
                "message": record.getMessage(),
                **getattr(record, "fields", {}),
            }
        )


def failure(error):
    return JSONResponse(
        {"status": error.status, "code": error.code},
        status_code=error.status,
        media_type="application/problem+json",
    )


async def monitor(request, call_next):
    try:
        correlation = str(UUID(request.headers.get("X-Correlation-ID", "")))
    except ValueError:
        correlation = str(uuid4())
    start = perf_counter()
    try:
        response = await call_next(request)
    except Exception as exc:  # noqa: BLE001 - final HTTP error boundary
        # Never pass exception text, SQL parameters, bodies or tokens to ordinary logs.
        log.error(
            "request failed",
            extra={"fields": {"correlation_id": correlation, "error": type(exc).__name__}},
        )
        response = failure(Problem(500, "INTERNAL_ERROR"))
    elapsed = perf_counter() - start
    route = getattr(request.scope.get("route"), "path", "unmatched")
    status = response.status_code
    method = request.method if request.method in {"GET", "POST", "HEAD", "OPTIONS"} else "OTHER"
    requests.labels(method, route, status).inc()
    latency.labels(route).observe(elapsed)
    level = logging.ERROR if status >= 500 else logging.WARNING if status >= 400 else logging.INFO
    log.log(
        level,
        "request",
        extra={
            "fields": {
                "correlation_id": correlation,
                "method": method,
                "route": route,
                "status": status,
                "duration_ms": round(elapsed * 1000, 2),
            }
        },
    )
    response.headers["X-Correlation-ID"] = correlation
    response.headers["Cache-Control"] = "no-store"
    return response


def metrics():
    return Response(generate_latest(), headers={"Content-Type": CONTENT_TYPE_LATEST})
