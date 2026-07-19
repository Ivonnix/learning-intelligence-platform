from typing import Any, Annotated

from fastapi import Depends
from redis.asyncio import Redis
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.redis import get_redis
from app.database.session import get_db_session

# Annotated type definitions for clean, modern dependency injection syntax
DatabaseSession = Annotated[AsyncSession, Depends(get_db_session)]
RedisClient = Annotated[Redis[Any], Depends(get_redis)]
