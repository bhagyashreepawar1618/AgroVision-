from inference import load_model, predict

if __name__ == "__main__":
    model, preprocessor = load_model()

    sample = {
        "Crop": "rice",
        "Season": "KHARIF",
        "State": "Punjab",
        "Annual_Rainfall": 1200.0,
        "Fertilizer_per_hectare": 150.0,
        "Pesticide_per_hectare": 0.30,
    }

    result = predict(sample, model, preprocessor)
    print("Predicted yield:", result)