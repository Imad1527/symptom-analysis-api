from fastapi import FastAPI
from app.schemas import SymptomRequest
from app.classifier import SymptomClassifier
from app.model import doctor_mapping

app = FastAPI()

classifier = SymptomClassifier()


@app.post("/analyze")
def analyze_symptom(request: SymptomRequest):

    category = classifier.predict(request.text)

    doctor = doctor_mapping.get(category, "General Physician")

    return {
        "category": category,
        "doctor": doctor
    }

@app.get("/")
def home():
    return {"message": "Symptom Analysis API is running"}