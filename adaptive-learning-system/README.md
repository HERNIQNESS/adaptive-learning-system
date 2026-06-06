# AI-Powered Adaptive Learning System

FastAPI + Groq + Aiven PostgreSQL capstone project.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env        # fill in DATABASE_URL and GROQ_API_KEY
```

Run the schema once against your Aiven database:
```bash
psql $DATABASE_URL -f sql/schema.sql
```

Test your DB connection:
```bash
python db_test.py
```

Start the server:
```bash
uvicorn app.main:app --reload
```

Interactive docs: `http://localhost:8000/docs`

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/students/create` | Register a new student |
| GET | `/students/{id}` | Get a student by ID |
| POST | `/quiz/submit-answer` | Submit an answer, get AI feedback |
| POST | `/quiz/generate-question` | Generate a question via Groq |
| GET | `/progress/{student_id}` | Progress breakdown by topic |
| GET | `/analytics/struggling?threshold=50` | Students below score threshold |
| GET | `/analytics/hardest-topic` | Topics with lowest average scores |
| GET | `/analytics/student-report/{student_id}` | Full student report |

## Project Structure

```
adaptive-learning-system/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models/schemas.py
│   ├── routes/
│   │   ├── students.py
│   │   ├── answers.py
│   │   ├── progress.py
│   │   └── analytics.py
│   └── services/groq_service.py
├── sql/schema.sql
├── db_test.py
├── requirements.txt
├── .env.example
└── .gitignore
```
