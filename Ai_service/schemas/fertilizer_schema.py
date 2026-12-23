from pydantic import BaseModel, Field
from typing import Annotated

class FertilizerRequest(BaseModel):
    Temperature: Annotated[float, Field(..., description = "Temperature in degree Celsius")]
    Humidity: Annotated[float, Field(..., ge = 0, le = 100,description = "Humidity in percentage")]
    Moisture: Annotated[float, Field(..., ge = 0, le = 100,description = "Moisture in percentage")]
    Soil_Type: Annotated[str, Field(..., description = "Type of soil")]
    Crop_Type: Annotated[str, Field(..., description = "Type of crop")]
    Nitrogen: Annotated[float, Field(..., ge = 0, description = "Nitrogen content in the soil")]
    Potassium: Annotated[float, Field(..., ge = 0, description = "Potassium content in the soil")]
    Phosphorous: Annotated[float, Field(..., ge = 0, description = "Phosphorous content in the soil")]
    
class FertilizerResponse(BaseModel):
    fertilizer: Annotated[str, Field(..., description = "Recommended fertilizer")]
    confidence: Annotated[float, Field(..., description = "Confidence score of the recommendation")]