from collections.abc import Iterator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Session

from app.core.config import settings

engine = create_engine(settings.database_url, pool_size=5, max_overflow=10)

SessionLocal = sessionmaker(engine, expire_on_commit=False)

class Base(DeclarativeBase):
    """ Base class """

def get_session() -> Iterator[Session]:
    with SessionLocal() as session:
        yield session