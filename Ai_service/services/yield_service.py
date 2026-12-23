import sys
from functools import lru_cache
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path: #sys.path is a list of directories where Python searches for modules when you write an import statement. 
    sys.path.insert(0, str(PROJECT_ROOT)) #This adds your project root directory to Python's module search path at the zero-th index(beginning) of the list. This ensures that when you import modules, Python will first look in your project directory before checking other locations.

from ML_Models.yield_prediction import inference as yield_inference
from schemas.yield_schema import YieldRequest

@lru_cache(maxsize=1)
def _get_model():
    return yield_inference.load_model()

def predict_yield(request: YieldRequest) -> float:
    model, preprocessor = _get_model()
    return yield_inference.predict(request.model_dump(), model, preprocessor)