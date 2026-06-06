import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "llama3-8b-8192"

def get_feedback(topic: str, question: str, student_answer: str, correct_answer: str, is_correct: bool) -> str:
    if is_correct:
        prompt = (
            f"A student correctly answered a {topic} question.\n"
            f"Question: {question}\n"
            f"Their answer: {student_answer}\n"
            "Give brief praise and one follow-up challenge to deepen understanding. Under 80 words."
        )
    else:
        prompt = (
            f"A student got a {topic} question wrong.\n"
            f"Question: {question}\n"
            f"Student's answer: {student_answer}\n"
            f"Correct answer: {correct_answer}\n"
            "Explain the mistake clearly, give a simple example, and one tip to remember it. Under 120 words."
        )

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=200,
    )
    return response.choices[0].message.content.strip()


def generate_question(topic: str, difficulty: str) -> dict:
    prompt = (
        f"Generate one {difficulty}-level quiz question about {topic}.\n"
        "Respond in this exact format and nothing else:\n"
        "Question: <the question>\n"
        "Answer: <the correct answer>"
    )
    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=150,
    )
    text = response.choices[0].message.content.strip()
    lines = {line.split(":")[0].strip(): line.split(":", 1)[1].strip()
             for line in text.splitlines() if ":" in line}
    return {
        "topic": topic,
        "difficulty": difficulty,
        "question": lines.get("Question", text),
        "answer": lines.get("Answer", ""),
    }
