from fastapi import FastAPI
from schema import LoginPageFeatures
from predictor import predict_login_page

app = FastAPI(title="Fake Login Detection API")

@app.get("/")
def home():
    return {"message": "Fake Login Detection API Running"}

@app.post("/predict")
def predict(features: LoginPageFeatures):
    prediction, probability = predict_login_page(features.dict())

    result = "Fake Login Page" if prediction == 1 else "Legitimate Page"

    return {
        "prediction": result,
        "risk_score": round(float(probability), 3)
    }
