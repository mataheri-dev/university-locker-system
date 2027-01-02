import os

from alembic import context
from sqlalchemy import create_engine

from services import audit  # noqa: F401
from services.allocation import models as allocation  # noqa: F401
from services.common import Base
from services.locations import models as locations  # noqa: F401
from services.reservations import models as reservations  # noqa: F401
from services.student import models as student  # noqa: F401

engine = create_engine(os.environ["DATABASE_URL"])
with engine.connect() as connection:
    context.configure(connection=connection, target_metadata=Base.metadata)
    with context.begin_transaction():
        context.run_migrations()
engine.dispose()
