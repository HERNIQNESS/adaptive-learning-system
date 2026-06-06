CREATE SCHEMA IF NOT EXISTS learning;

CREATE TABLE IF NOT EXISTS learning.students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE,
    joined_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS learning.quiz_results (
    id SERIAL PRIMARY KEY,
    student_id INTEGER REFERENCES learning.students(id),
    topic VARCHAR(100) NOT NULL,
    question TEXT NOT NULL,
    student_answer TEXT NOT NULL,
    correct_answer TEXT NOT NULL,
    is_correct BOOLEAN NOT NULL,
    response_time_seconds FLOAT DEFAULT 0.0,
    ai_feedback TEXT,
    submitted_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS learning.performance_history (
    id SERIAL PRIMARY KEY,
    student_id INTEGER REFERENCES learning.students(id),
    topic VARCHAR(100) NOT NULL,
    avg_score NUMERIC(5,2),
    total_attempts INTEGER DEFAULT 0,
    last_updated TIMESTAMP DEFAULT NOW(),
    UNIQUE(student_id, topic)
);
