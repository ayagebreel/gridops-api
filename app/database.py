import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy.pool import StaticPool

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///./gridops.db"
)

TEST_DATABASE_URL = os.getenv(
    "TEST_DATABASE_URL",
    "sqlite://"
)


def create_db_engine(database_url: str):
    engine_kwargs = {}

    if database_url.startswith("sqlite"):
        engine_kwargs["connect_args"] = {
            "check_same_thread": False
        }

        if database_url in ("sqlite://", "sqlite:///:memory:"):
            engine_kwargs["poolclass"] = StaticPool

    return create_engine(
        database_url,
        **engine_kwargs
    )


engine = create_db_engine(DATABASE_URL)
test_engine = create_db_engine(TEST_DATABASE_URL)


SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


class Base(DeclarativeBase):
    pass


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()