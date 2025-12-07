import redis.asyncio as redis

from src.config import EnvSettings

env_settings = EnvSettings()


async def get_redis_client():
    client = redis.Redis(
        host=env_settings.redis_host,
        port=env_settings.redis_port,
        db=env_settings.redis_db,
    )
    try:
        yield client
    finally:
        await client.close()
