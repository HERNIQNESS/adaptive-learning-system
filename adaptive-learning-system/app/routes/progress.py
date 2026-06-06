from fastapi import APIRouter, HTTPException
from app.database import get_pool

router = APIRouter(tags=["Progress"])

@router.get("/progress/{student_id}")
async def get_progress(student_id: int):
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch(
            """
            SELECT topic,
                   ROUND(AVG(is_correct::int) * 100, 1) AS avg_score_pct,
                   COUNT(*) AS total_attempts,
                   ROUND(AVG(response_time_seconds)::numeric, 1) AS avg_time_seconds
            FROM learning.quiz_results
            WHERE student_id = $1
            GROUP BY topic
            ORDER BY avg_score_pct ASC
            """,
            student_id,
        )
    if not rows:
        raise HTTPException(status_code=404, detail="No results found for this student")
    return [dict(r) for r in rows]
