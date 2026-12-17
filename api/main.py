import logging
from contextlib import asynccontextmanager
from typing import AsyncIterator

import joblib
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from api.database import (
    DatabaseError,
    get_prediction_count,
    get_prediction_history,
    initialize_database,
    save_prediction,
)
from api.schemas import ReviewInput


logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    initialize_database()
    yield


app = FastAPI(title="Movie Sentiment Analysis API", lifespan=lifespan)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


tfidf = joblib.load("tfidf_vectorizer.joblib")
model = joblib.load("sentiment_best_model.joblib")

@app.get("/")
def home():
    return {"message": "Movie Sentiment API is running"}

@app.post("/predict")
def predict(data: ReviewInput):
    original_review = data.review
    review = original_review.strip()

    if not review:
        return {"error": "Please enter a review"}

    review_vec = tfidf.transform([review])
    prediction = model.predict(review_vec)[0]
    probabilities = model.predict_proba(review_vec)[0]
    confidence = float(max(probabilities))

    sentiment_label = "positive" if prediction == 1 else "negative"
    confidence_percent = round(confidence * 100, 2)

    try:
        save_prediction(original_review, sentiment_label, confidence_percent)
    except DatabaseError as exc:
        logger.exception("Could not save a successful prediction.")
        raise HTTPException(
            status_code=500,
            detail="Prediction succeeded, but could not be saved.",
        ) from exc

    return {
        "review": review,
        "sentiment": sentiment_label,
        "confidence": confidence_percent,
    }


@app.get("/history")
def history():
    try:
        return get_prediction_history()
    except DatabaseError as exc:
        logger.exception("Could not load prediction history.")
        raise HTTPException(
            status_code=500,
            detail="Could not load prediction history.",
        ) from exc


@app.get("/stats")
def stats():
    try:
        return {"total_predictions": get_prediction_count()}
    except DatabaseError as exc:
        logger.exception("Could not count saved predictions.")
        raise HTTPException(
            status_code=500,
            detail="Could not load prediction statistics.",
        ) from exc