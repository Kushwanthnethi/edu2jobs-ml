from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict
import joblib
import numpy as np

app = FastAPI()

# ✅ Load artifacts ONCE
model = joblib.load("model/job_model.pkl")
vectorizer = joblib.load("model/vectorizer.pkl")
label_encoder = joblib.load("model/label_encoder.pkl")

class Education(BaseModel):
    degree: str
    specialization: str
    cgpa: float

class PredictionRequest(BaseModel):
    educations: List[Education]
    certifications: List[Dict] = []

@app.post("/predict")
def predict(req: PredictionRequest):
    try:
        edu = req.educations[0]

        text = f"{edu.degree} {edu.specialization}"

        # Transform using SAME vectorizer
        X = vectorizer.transform([text])

        probs = model.predict_proba(X)[0]

        top_indices = np.argsort(probs)[::-1][:3]

        result = {
            label_encoder.inverse_transform([i])[0]: float(probs[i])
            for i in top_indices
        }

        return {"predictedRoles": result}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

print("Model classes:", model.classes_)
