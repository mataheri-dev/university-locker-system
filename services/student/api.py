from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from typing import Annotated
from uuid import UUID

import jwt
from fastapi import APIRouter, Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pwdlib import PasswordHash
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from services.common import DB, Problem
from services.student.models import Account, Grant

router = APIRouter()
passwords = PasswordHash.recommended()
bearer = HTTPBearer(auto_error=False)


@dataclass(frozen=True)
class Principal:
    id: UUID
    name: str
    role: str
    sites: frozenset[UUID]

    def require_site(self, site: UUID):
        if site not in self.sites:
            raise Problem(403, "FORBIDDEN")

    def require_student(self):
        if self.role != "Student":
            raise Problem(403, "FORBIDDEN")


class Login(BaseModel):
    model_config = ConfigDict(extra="forbid")
    username: str = Field(min_length=1, max_length=80)
    password: str = Field(min_length=1, max_length=256)


@router.post("/demo/login")
def login(body: Login, request: Request, db: DB):
    user = db.scalar(select(Account).filter_by(name=body.username))
    if not user or not user.enabled or not passwords.verify(body.password, user.password_hash):
        raise Problem(401, "UNAUTHENTICATED")
    token = jwt.encode(
        {
            "iss": "locker-demo",
            "aud": "locker-api",
            "sub": str(user.id),
            "exp": datetime.now(UTC) + timedelta(minutes=30),
        },
        request.app.state.secret,
        algorithm="HS256",
    )
    return {"access_token": token, "token_type": "bearer"}


def resolve(db: Session, subject: UUID, *, lock=False) -> Principal:
    stmt = select(Account).where(Account.id == subject).execution_options(populate_existing=True)
    account = db.scalar(stmt.with_for_update() if lock else stmt)
    if not account or not account.enabled:
        raise Problem(401, "UNAUTHENTICATED")
    if account.role not in {"Student", "University Administrator", "Locker Operator"}:
        raise Problem(403, "FORBIDDEN")
    sites = db.scalars(select(Grant.site_id).filter_by(account_id=subject))
    return Principal(subject, account.name, account.role, frozenset(sites))


def authenticate(
    request: Request,
    db: DB,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)],
):
    if not credentials or not request.app.state.demo:
        raise Problem(401, "UNAUTHENTICATED")
    try:
        claims = jwt.decode(
            credentials.credentials,
            request.app.state.secret,
            algorithms=["HS256"],
            issuer="locker-demo",
            audience="locker-api",
            options={"require": ["exp", "sub"]},
        )
        subject = UUID(claims["sub"])
    except (jwt.InvalidTokenError, ValueError):
        raise Problem(401, "UNAUTHENTICATED") from None
    principal = resolve(db, subject)
    db.rollback()  # Release the read connection before dispatching the command.
    return principal


User = Annotated[Principal, Depends(authenticate)]


@router.get("/me")
def profile(user: User):
    return {"id": user.id, "name": user.name, "role": user.role}
