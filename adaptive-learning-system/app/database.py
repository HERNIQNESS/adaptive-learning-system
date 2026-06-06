import os
import asyncpg
from dotenv import load_dotenv

load_dotenv()

_pool = None

async def get_pool() -> asyncpg.Pool:
    global _pool
    if _pool is None:
        try:
            _pool = await asyncpg.create_pool(os.getenv("DATABASE_URL"))
            print("Database pool created successfully")
        except Exception as e:
            print("Failed to connect to database:", e)
            raise
    return _pool

async def close_pool():
    global _pool
    if _pool:
        await _pool.close()
        _pool = None
