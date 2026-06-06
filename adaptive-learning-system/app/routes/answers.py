from fastapi import APIRouter, HTTPException
from app.database import get_pool
from app.models.schemas import AnswerSubmission, QuestionRequest
from app.services.groq_service import get_feedback, generate_question

router = APIRouter(tags=["Quiz"])

@router.post("/quiz/submit-answer")
async def submit_answer(payload: AnswerSubmission):
    is_correct = payload.answer.strip().lower() == payload.correct_answer.strip().lower()

    try:
        ai_feedback = get_feedback(
            payload.topic, payload.question,
            payload.answer, payload.correct_answer, is_correct,
        )
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Groq error: {e}")

    pool = await get_pool()
    async with pool.acquire() as conn:
        await conn.execute(
            """
            INSERT INTO learning.quiz_results
              (student_id, topic, question, student_answer, correct_answer,
               is_correct, response_time_seconds, ai_feedback)
            VALUES ($1,$2,$3,$4,$5,$6,$7,$8)
            """,
            payload.student_id, payload.topic, payload.question,
            payload.answer, payload.correct_answer,
            is_correct, payload.response_time_seconds, ai_feedback,
        )

        score = 1.0 if is_correct else 0.0
        await conn.execute(
            """
            INSERT INTO learning.performance_history (student_id, topic, avg_score, total_attempts)
            VALUES ($1, $2, $3, 1)
            ON CONFLICT (student_id, topic) DO UPDATE SET
                avg_score = (
                    performance_history.avg_score * performance_history.total_attempts + $3
                ) / (performance_history.total_attempts + 1),
                total_attempts = performance_history.total_attempts + 1,
                last_updated = NOW()
            """,
            payload.student_id, payload.topic, score,
        )

    return {
        "status": "success",
        "student_id": payload.student_id,
        "topic": payload.topic,
        "question": payload.question,
        "your_answer": payload.answer,
        "correct_answer": payload.correct_answer,
        "is_correct": is_correct,
        "response_time_seconds": payload.response_time_seconds,
        "ai_feedback": ai_feedback,
    }

@router.post("/quiz/generate-question")
async def generate(payload: QuestionRequest):
    try:
        return generate_question(payload.topic, payload.difficulty)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Groq error: {e}")
