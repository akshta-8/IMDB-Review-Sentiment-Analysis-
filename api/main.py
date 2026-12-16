import joblib
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.schemas import ReviewInput

app = FastAPI(title="Movie Sentiment Analysis API")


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
    review = data.review.strip()

    if not review:
        return {"error": "Please enter a review"}

    review_vec = tfidf.transform([review])
    prediction = model.predict(review_vec)[0]
    probabilities = model.predict_proba(review_vec)[0]
    confidence = float(max(probabilities))

    sentiment_label = "positive" if prediction == 1 else "negative"

    return {
        "review": review,
        "sentiment": sentiment_label,
        "confidence": round(confidence * 100, 2)
    }