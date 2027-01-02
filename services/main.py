import os
import secrets
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from redis import Redis, RedisError
from redis.backoff import NoBackoff
from redis.retry import Retry
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError

from services.common import Problem
from services.locations import api as locations
from services.observability import failure, log, metrics, monitor
from services.reservations import api as reservations
from services.student import api as student


@asynccontextmanager
async def lifespan(app):
    app.state.engine = create_engine(
        os.environ["DATABASE_URL"],
        pool_pre_ping=True,
        connect_args={"connect_timeout": 3},
        hide_parameters=True,
    )
    app.state.cache = Redis.from_url(
        os.environ["REDIS_URL"],
        socket_connect_timeout=0.25,
        socket_timeout=0.25,
        retry=Retry(NoBackoff(), 0),
    )
    app.state.secret = secrets.token_bytes(32)
    log.setLevel(os.getenv("LOG_LEVEL", "INFO"))
    log.debug("application ready")
    try:
        yield
    finally:
        app.state.engine.dispose()
        app.state.cache.close()


def create_app():
    app = FastAPI(title="Campus Lockers", lifespan=lifespan)
    app.state.demo = os.getenv("DEMO_MODE") == "1"
    if app.state.demo:
        app.include_router(student.router)
    app.include_router(locations.router)
    app.include_router(reservations.router)
    app.middleware("http")(monitor)
    app.get("/metrics", include_in_schema=False)(metrics)

    @app.exception_handler(Problem)
    async def domain_error(request, error):
        return failure(error)

    @app.exception_handler(RequestValidationError)
    async def bad_input(request, error):
        return failure(Problem(400, "INVALID_REQUEST"))

    @app.get("/health")
    def health(request: Request):
        try:
            with request.app.state.engine.connect() as conn:
                conn.execute(text("SELECT 1 FROM sites LIMIT 1"))
        except SQLAlchemyError:
            return JSONResponse({"database": "down"}, status_code=503)
        try:
            request.app.state.cache.ping()
            cache = "up"
        except RedisError:
            cache = "degraded"
        return {"database": "up", "cache": cache}

    return app


app = create_app()
