from pathlib import Path
import joblib
import pandas as pd

MODEL_DIR = Path(__file__).parent / "model"

FEATURE_COLUMNS = ["Temperature", "Humidity", "Moisture", "Soil Type", "Crop Type", "Nitrogen", "Potassium", "Phosphorous"]

def load_model():
    model = joblib.load(MODEL_DIR / "model.pkl")
    preprocessor = joblib.load(MODEL_DIR / "preprocessor.pkl")
    return model, preprocessor

def _normalize(text):
    return " ".join(str(text).split()).lower()

def get_category_lookup(preprocessor):
    encoder = preprocessor.named_transformers_["OneHotEncoder"]
    return {
        column: {_normalize(value): value for value in categories}
        for column, categories in zip(encoder.feature_names_in_, encoder.categories_) #encoder.feature_names_in This contains the names of the input columns that the encoder was fitted on. encoder.categories_ This contains the unique categories learned for each column during fitting.
    }
    
def validate_input(input_data, preprocessor):
    missing = [col for col in FEATURE_COLUMNS if col not in input_data]
    if missing:
        raise ValueError(f"Missing fields: {missing}")
    
    cleaned = dict(input_data)
    lookup = get_category_lookup(preprocessor)
    for column, mapping in lookup.items():
        key = _normalize(input_data[column])
        if key not in mapping:
            raise ValueError(
                f"Unknown {column}: {input_data[column]!r}. "
                f"Must be one of: {sorted(mapping.values())}"
            )
        cleaned[column] = mapping[key]
    return cleaned

def predict(input_data, model, preprocessor):
    input_data = validate_input(input_data, preprocessor)
    df = pd.DataFrame([input_data], columns = FEATURE_COLUMNS)
    transformed = preprocessor.transform(df)
    probabilities = model.predict_proba(transformed)[0] #predict_proba returns an array of shape (n_samples, n_classes) containing the predicted probabilities for each class. Since we have only one sample, we take the first row [0] to get the probabilities for that sample.
    best = probabilities.argmax() #argmax() returns the index(position) of the largest value.
    return {
        "fertilizer": str(model.classes_[best]), #model.classes_ contains the class labels (fertilizer names) that the model was trained on.
        "confidence": round(float(probabilities[best]), 4),
    }