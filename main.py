from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow CORS (for React Native app)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "SafeTourist Risk API is running."}

@app.get("/predict")
def predict_risk(lat: float = Query(...), lng: float = Query(...), hour: int = Query(...)):
    """
    Dummy AI that predicts risk by time of day:
    - High: Night (20 to 6)
    - Medium: Afternoon (12 to 20)
    - Low: Morning (6 to 12)
    """

    if hour >= 20 or hour <= 6:
        risk = "high"
    elif 12 <= hour < 20:
        risk = "medium"
    else:
        risk = "low"

    return {
        "risk_score": risk,
        "message": f"Risk for location ({lat}, {lng}) at hour {hour} is {risk.upper()}."
    }