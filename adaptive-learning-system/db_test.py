import asyncio
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from app.database import get_pool, close_pool

async def test():
    pool = await get_pool()
    async with pool.acquire() as conn:
        try:
            result = await conn.fetch("SELECT * FROM learning.students;")
            if not result:
                print("Connection successful — table is empty.")
            else:
                print(f"Success! Found {len(result)} student(s):")
                for row in result:
                    print(dict(row))
        except Exception as e:
            print(f"Query error: {e}")
    await close_pool()
    print("Connection closed.")

if __name__ == "__main__":
    asyncio.run(test())
