from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import joblib

Titanic_app = FastAPI()

model = joblib.load('model.pkl')
scaler = joblib.load('scaler.pkl')

embarked_list = ['Q', 'S']


class SchemaTitanic(BaseModel):
    Pclass: int
    Age: int
    Fare: float
    Sex: str
    Embarked: str


@Titanic_app.post('/predict/', response_model=dict)
async def predict(titanic: SchemaTitanic):
    titanic_dict = titanic.dict()

    sex_str = titanic_dict.pop('Sex')
    sex_1_0 = [1 if sex_str.lower() == 'female' else 0]


    embarked_str = titanic_dict.pop('Embarked')
    embarked_1_0 = [
        1 if embarked_str.upper() == i else 0 for i in embarked_list
    ]

    data = list(titanic_dict.values()) + sex_1_0 + embarked_1_0

    scaled_data = scaler.transform([data])
    pred = model.predict(scaled_data)[0]

    final_pred = 'Survived' if pred == 1 else 'Not Survived'
    return {'Answer': final_pred}


if __name__ == "__main__":
    uvicorn.run(Titanic_app, host="127.0.0.1", port=8000)
