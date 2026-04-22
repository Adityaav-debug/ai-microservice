from fastapi import FastAPI
from pydantic import BaseModel
import os

app = FastAPI()

# Environment variables
PORT = int(os.getenv("PORT", 8000))
MODEL_NAME = os.getenv("MODEL_NAME", "mock-sentiment")

class InputText(BaseModel):
    text: str

# Mock AI Model
def predict_sentiment(text: str):
    text = text.lower()
    if "happy" in text or "good" in text:
        return "positive"
    elif "sad" in text or "bad" in text:
        return "negative"
    return "neutral"

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/predict")
def predict(input: InputText):
    result = predict_sentiment(input.text)
    return {
        "model": MODEL_NAME,
        "input": input.text,
        "prediction": result
    }
