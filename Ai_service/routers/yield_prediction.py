from fastapi import APIRouter, HTTPException
from schemas.yield_schema import YieldRequest, YieldResponse
from services.yield_service import predict_yield

#APIRouter is a small piece of the API that lives in its own file. prefix="/predict" puts /predict in front of every route here, so this endpoint becomes POST /predict/yield
router = APIRouter(prefix="/predict", tags=["Yield Prediction"])

@router.post("/yield", response_model=YieldResponse)
def predict_yield_endpoint(request: YieldRequest):
    try:
        result = predict_yield(request)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error))
    return YieldResponse(predicted_yield=result)