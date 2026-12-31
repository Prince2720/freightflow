from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="ML service")


class DelayRequest(BaseModel):
    shipment_id: str


class DelayResponse(BaseModel):
    shipment_id: str
    model_version: str
    delay_probability: float
    risk_level: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/v1/ai/delay/predict", response_model=DelayResponse)
def predict_delay(req: DelayRequest):
    # MOCK: fixed values until a real model is trained
    return DelayResponse(shipment_id=req.shipment_id, model_version="mock",
                         delay_probability=0.5, risk_level="MEDIUM")
