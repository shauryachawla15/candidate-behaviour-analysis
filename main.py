from fastapi import FastAPI
from analyzer import generate_report
from datetime import datetime

app = FastAPI(
    title="AI Candidate Behavioral Analysis API",
    description="An AI-powered system that analyzes interview responses and generates behavioral insights such as confidence, clarity, sentiment, and technical depth.",
    version="1.0"
)


@app.get("/")
def home():
    return {
        "message": "Candidate Behavioral Analysis API",
        "system": "AI Interview Evaluation Engine",
        "model": "behavioral-nlp-analyzer-v1.0"
    }


@app.post("/analyze")
def analyze(answer: str):

    report = generate_report(answer)

    return {
        "analysis": report,
        "evaluation_model": "behavioral-nlp-analyzer-v1.0",
        "timestamp": datetime.utcnow()
    }