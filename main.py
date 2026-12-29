from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="Prediction Studen Price")
model = joblib.load("app/prediction_studen_price.pkl")

class StudentScore(BaseModel):
    Hours_Studied: float
    Previous_Scores:float
    Sleep_Hours: float	
    Sample_Question_Papers_Practiced: float

@app.post("/predict")
def predict(data:StudentScore):
    input_data = np.array([[data.Hours_Studied, data.Previous_Scores, data.Sleep_Hours, data.Sample_Question_Papers_Practiced]])
    prediction = model.predict(input_data)
    return {"prediction": int(prediction[0])}

