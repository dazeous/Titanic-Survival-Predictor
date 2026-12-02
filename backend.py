from fastapi import FastAPI
from fastapi.responses import JSONResponse
import joblib
from pydantic import BaseModel, Field
from typing import Literal, Annotated
import pandas as pd


app = FastAPI()

model = joblib.load("titanic_pipeline.pkl")


@app.get("/")
def health_check():
    return {"status": "ok"}

class Passenger(BaseModel):
    gender: Annotated[Literal['male', 'female'], Field(..., description='Gender of the person')]
    age: Annotated[int, Field(..., description='age of the person', gt=0, lt=101)]
    pclass: Annotated[Literal[1, 2, 3], Field(..., description='Passenger Class of the person')]

@app.post('/predict')
def predict_survival(passenger: Passenger):
    new_passenger = pd.DataFrame([{
        'Sex': passenger.gender,
        'Pclass': passenger.pclass,
        'Age': passenger.age
    }])
    prediction = int(model.predict(new_passenger)[0])
    probability = f'{model.predict_proba(new_passenger)[0][1]: .2%}'
    return JSONResponse(status_code=200, content={'prediction': prediction, 'probability': probability})