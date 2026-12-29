import random

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from models import Calculation
from schemas import CalculationRequest, CalculationResponse


# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI
app = FastAPI(
            title="BetzyTech Love Calculator API",
                description="A playful name compatibility calculator for entertainment.",
                    version="1.0.0"
                    )
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Result messages
def get_result_message(score: int) -> str:
    if score >= 80:
        return "A lovely match! Keep spreading positive energy."
    elif score >= 60:
        return "Looking promising! Keep the good vibes going."
    elif score >= 40:
        return "A friendly connection! Enjoy getting to know each other."
    else:
        return "Every connection is unique. Keep smiling!"


# Welcome endpoint
@app.get("/")
def home():
    return {
            "message": "Welcome to BetzyTech Love Calculator API",                                                                        "note": "Scores are randomly generated for entertainment only."
                                                                                        }


# Calculate compatibility
@app.post("/api/calculate", response_model=CalculationResponse)
def calculate_compatibility(
        request: CalculationRequest,
        db: Session = Depends(get_db)
        ):
    first_name = request.first_name.strip()
    second_name = request.second_name.strip()
    score = random.randint(1, 100)
    message = get_result_message(score)
    calculation = Calculation(                                                                                                first_name=first_name,                                                                              second_name=second_name,
                              compatibility_score=score
                              )
    db.add(calculation)
    db.commit()
    db.refresh(calculation)
    return {
            "id": calculation.id,
            "first_name": calculation.first_name,
            "second_name": calculation.second_name,
            "compatibility_score": calculation.compatibility_score,
            "message": message}
