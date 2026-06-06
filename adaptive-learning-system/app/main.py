from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from app.database import get_pool, close_pool
from app.routes import students, answers, progress, analytics

@asynccontextmanager
async def lifespan(app: FastAPI):
    await get_pool()
    yield
    await close_pool()

app = FastAPI(
    title="Student Adaptive Learning API",
    description="A platform for students to learn and receive AI-powered feedback on quiz answers.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

app.include_router(students.router)
app.include_router(answers.router)
app.include_router(progress.router)
app.include_router(analytics.router)

@app.get("/")
async def root():
    return {"message": "Adaptive Learning API is up and running"}