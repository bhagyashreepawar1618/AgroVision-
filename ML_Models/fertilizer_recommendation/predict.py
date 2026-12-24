from inference import load_model, predict

if __name__ == "__main__": #this block of code will only run if the script is executed directly, not when imported as a module.
    model, preprocessor = load_model()

    samples = {
        "high nitrogen, no P or K": {
            "Temperature": 29, "Humidity": 57, "Moisture": 38,
            "Soil Type": "Black", "Crop Type": "Sugarcane",
            "Nitrogen": 38, "Potassium": 0, "Phosphorous": 0,
        },
        "high phosphorous, no K": {
            "Temperature": 31, "Humidity": 60, "Moisture": 40,
            "Soil Type": "red", "Crop Type": "cottonn",
            "Nitrogen": 12, "Potassium": 0, "Phosphorous": 38,
        },
    }

    for name, sample in samples.items():
        print(name, "->", predict(sample, model, preprocessor))