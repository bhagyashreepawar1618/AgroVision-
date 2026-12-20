from pydantic import BaseModel, Field
from typing import Annotated

class YieldRequest(BaseModel):
    Crop: Annotated[str, Field(..., description = "Name of the crop for which yield prediction is to be made")]
    Season: Annotated[str, Field(..., description = "Season in which the crop is grown")]
    State: Annotated[str, Field(..., description = "State in which the crop is grown")]
    Annual_Rainfall: Annotated[float, Field(ge=0, description = "Annual rainfall in mm")]
    Fertilizer_per_hectare: Annotated[float, Field(ge=0, description = "Fertilizer usage per hectare")]
    Pesticide_per_hectare: Annotated[float, Field(ge=0, description = "Pesticide usage per hectare")]

class YieldResponse(BaseModel):
    predicted_yield: float