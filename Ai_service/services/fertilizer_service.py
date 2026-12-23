import sys
from functools import lru_cache
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path: #sys.path is a list of directories where Python searches for modules when you write an import statement. 
    sys.path.insert(0, str(PROJECT_ROOT)) #This adds your project root directory to Python's module search path at the zero-th index(beginning) of the list. This ensures that when you import modules, Python will first look in your project directory before checking other locations.

from ML_Models.fertilizer_recommendation import inference as fertilizer_inference
from schemas.fertilizer_schema import FertilizerRequest

@lru_cache(maxsize=1) 
def _get_model():
    return fertilizer_inference.load_model()

def predict_fertilizer(request: FertilizerRequest) -> dict:
    model, preprocessor = _get_model()
    data = request.model_dump() #.model_dump() converts that Pydantic object(FertilizerRequest) into a normal Python dictionary.
    data["Soil Type"] = data.pop("Soil_Type")
    data["Crop Type"] = data.pop("Crop_Type")
    return fertilizer_inference.predict(data, model, preprocessor)