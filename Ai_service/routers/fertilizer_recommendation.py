from fastapi import APIRouter, HTTPException
from schemas.fertilizer_schema import FertilizerRequest, FertilizerResponse
from services.fertilizer_service import predict_fertilizer

router = APIRouter(prefix = "/predict", tags = ["Fertilizer Recommendation"])

@router.post("/fertilizer", response_model = FertilizerResponse)
def predict_fertilizer_endpoint(request: FertilizerRequest):
    try:
        result = predict_fertilizer(request)
    except ValueError as error:
        raise HTTPException(status_code = 422, detail = str(error))
    return FertilizerResponse(**result)