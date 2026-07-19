from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import declarative_base

from app.config.settings import settings

# Create the asynchronous database engine
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=False,  # Keep it quiet; can be enabled if needed in settings
    pool_size=10,
    max_overflow=20,
    future=True,
)

# Create the session factory
async_session_maker = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# Declarative Base for models
Base = declarative_base()


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """Dependency for obtaining an asynchronous database session.

    Yields:
        AsyncSession: An active SQLAlchemy async session.
    """
    async with async_session_maker() as session:
        try:
            yield session
        finally:
            await session.close()
