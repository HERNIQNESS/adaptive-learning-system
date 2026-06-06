from fastapi import APIRouter
from app.database import get_pool

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("/struggling")
async def struggling_students(threshold: float = 50.0):
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch(
            """
            SELECT s.id, s.name, s.email,
                   ROUND(AVG(qr.is_correct::int) * 100, 1) AS avg_score_pct
            FROM learning.quiz_results qr
            JOIN learning.students s ON s.id = qr.student_id
            GROUP BY s.id, s.name, s.email
            HAVING AVG(qr.is_correct::int) * 100 < $1
            ORDER BY avg_score_pct ASC
            """,
            threshold,
        )
    return [dict(r) for r in rows]

@router.get("/hardest-topic")
async def hardest_topic():
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch(
            """
            SELECT topic,
                   ROUND(AVG(is_correct::int) * 100, 1) AS avg_score_pct,
                   COUNT(*) AS total_attempts
            FROM learning.quiz_results
            GROUP BY topic
            ORDER BY avg_score_pct ASC
            LIMIT 5
            """
        )
    return [dict(r) for r in rows]

@router.get("/student-report/{student_id}")
async def student_report(student_id: int):
    pool = await get_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch(
            """
            SELECT topic,
                   ROUND(AVG(is_correct::int) * 100, 1) AS avg_score_pct,
                   ROUND(AVG(response_time_seconds)::numeric, 1) AS avg_time_seconds,
                   COUNT(*) AS total_attempts
            FROM learning.quiz_results
            WHERE student_id = $1
            GROUP BY topic
            ORDER BY topic
            """,
            student_id,
        )
    return [dict(r) for r in rows]
