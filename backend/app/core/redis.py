from typing import Any, AsyncGenerator, Optional

from redis.asyncio import Redis, from_url
import structlog

from app.config.settings import settings

logger = structlog.get_logger(__name__)

# Private global placeholder for the Redis client singleton
_redis_client: Optional[Redis[Any]] = None


def get_redis_client() -> Redis[Any]:
    """Gets or initializes the global Redis client instance.

    Uses the redis-py async client which automatically manages its own
    connection pooling.

    Returns:
        Redis: The active Redis client instance.
    """
    global _redis_client
    if _redis_client is None:
        _redis_client = from_url(
            settings.REDIS_URL,
            encoding="utf-8",
            decode_responses=True,
        )
    return _redis_client


async def close_redis() -> None:
    """Closes the global Redis connection pool if initialized."""
    global _redis_client
    if _redis_client is not None:
        await _redis_client.close()
        _redis_client = None
        await logger.ainfo("Redis connection pool closed.")


async def get_redis() -> AsyncGenerator[Redis[Any], None]:
    """Dependency generator for injecting Redis client instances.

    Yields:
        Redis: An active Redis client from the connection pool.
    """
    client = get_redis_client()
    yield client


async def check_redis_health() -> bool:
    """Performs a ping health check on the Redis server.

    Returns:
        bool: True if Redis is healthy, False otherwise.
    """
    client = get_redis_client()
    try:
        # ping() returns True on success in redis-py async client
        response = await client.ping()
        return bool(response)
    except Exception as e:
        await logger.aerror("Redis health check failed", error=str(e))
        return False
