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
def get_valid_categories(preprocessor):
    encoder = preprocessor.named_transformers_["OneHotEncoder"]
    crops, seasons, states = encoder.categories_
    return {"Crop": set(crops), "Season": set(seasons), "State": set(states)}

NUMERIC_COLUMNS = ["Annual_Rainfall", "Fertilizer_per_hectare", "Pesticide_per_hectare"]

def validate_input(input_data, preprocessor):
    missing = [col for col in FEATURE_COLUMNS if col not in input_data]
    if missing:
        raise ValueError(f"Missing fields: {missing}")

    valid = get_valid_categories(preprocessor) #valid is a dictionary with three keys(crops, seasons, states), and each key holds a set of the allowed names.
    for column, allowed in valid.items():
        if input_data[column] not in allowed:
            raise ValueError(
                f"Unknown {column}: '{input_data[column]}'. "
                f"Must be one of: {sorted(allowed)}"
            )
    for column in NUMERIC_COLUMNS:
        value = input_data[column]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{column} must be a number, got {value!r}")
        if math.isnan(value) or value < 0:
            raise ValueError(f"{column} must be a non-negative number, got {value}")

def predict(input_data, model, preprocessor):
    validate_input(input_data, preprocessor)
    df = pd.DataFrame([input_data], columns=FEATURE_COLUMNS)
    transformed = preprocessor.transform(df)
    prediction = model.predict(transformed)
    return float(prediction[0])