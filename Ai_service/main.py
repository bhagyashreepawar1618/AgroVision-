from fastapi import FastAPI
from routers import yield_prediction, fertilizer_recommendation

app = FastAPI(title="AgroVision AI Service")

app.include_router(yield_prediction.router)
app.include_router(fertilizer_recommendation.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}