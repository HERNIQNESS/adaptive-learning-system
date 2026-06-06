from fastapi import APIRouter, HTTPException
from app.database import get_pool
from app.models.schemas import StudentCreate

router = APIRouter(prefix="/students", tags=["Students"])

@router.post("/create")
async def create_student(payload: StudentCreate):
    pool = await get_pool()
    async with pool.acquire() as conn:
        try:
            row = await conn.fetchrow(
                """
                INSERT INTO learning.students (name, email)
                VALUES ($1, $2)
                RETURNING id, name, email, joined_at
                """,
                payload.name, payload.email,
            )
            return dict(row)
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))

@router.get("/{student_id}")
async def get_student(student_id: int):
    pool = await get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow(
            "SELECT id, name, email, joined_at FROM learning.students WHERE id = $1",
            student_id,
        )
    if not row:
        raise HTTPException(status_code=404, detail="Student not found")
    return dict(row)
