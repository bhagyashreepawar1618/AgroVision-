import joblib
import pandas as pd
from pathlib import Path
import math

MODEL_DIR = Path(__file__).parent / "model"

def load_model():
    model = joblib.load(MODEL_DIR / "model.pkl")
    preprocessor = joblib.load(MODEL_DIR / "preprocessor.pkl")
    return model, preprocessor

FEATURE_COLUMNS = [
    "Crop", "Season", "State",
    "Annual_Rainfall", "Fertilizer_per_hectare", "Pesticide_per_hectare",
]

#add input checks
def _normalize(text):
    return " ".join(str(text).split()).lower()

def get_category_lookup(preprocessor):
    encoder = preprocessor.named_transformers_["OneHotEncoder"] #named_transformers_ allows us to access a fitted transformer using its name.
    crops, seasons, states = encoder.categories_ #encoder.categories_ contains the categories learned by the encoder, in the same order as the categorical columns supplied to it.
    return {
        "Crop": {_normalize(c): c for c in crops},
        "Season": {_normalize(s): s for s in seasons},
        "State": {_normalize(s): s for s in states},
    }

def validate_input(input_data, preprocessor):
    missing = [col for col in FEATURE_COLUMNS if col not in input_data]
    if missing:
        raise ValueError(f"Missing fields: {missing}")

    cleaned = dict(input_data)
    lookup = get_category_lookup(preprocessor)
    for column, mapping in lookup.items(): #column = "Crop" mapping = {"rice": "Rice", "wheat": "Wheat"}
        key = _normalize(input_data[column]) #This normalizes the user's input.
        if key not in mapping:
            raise ValueError(
                f"Unknown {column}: {input_data[column]!r}. "
                f"Must be one of: {sorted(mapping.values())}"
            )
        cleaned[column] = mapping[key]
        
    return cleaned
    
def predict(input_data, model, preprocessor):
    input_data = validate_input(input_data, preprocessor)
    df = pd.DataFrame([input_data], columns=FEATURE_COLUMNS)
    transformed = preprocessor.transform(df)
    prediction = model.predict(transformed)
    return float(prediction[0])