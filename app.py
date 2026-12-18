from pathlib import Path

from flask import Flask, jsonify, render_template, request
from joblib import load
import pandas as pd

from train import train_models

app = Flask(__name__)
MODEL_PATH = Path(__file__).parent / "models" / "weather_models.joblib"


def load_models():
    if not MODEL_PATH.exists():
        train_models()
    return load(MODEL_PATH)


models = load_models()


def weather_condition(rain_probability, cloud):
    if rain_probability >= 65:
        return "Rainy", "rain"
    if rain_probability >= 35 or cloud >= 65:
        return "Cloudy", "cloud"
    if cloud <= 25:
        return "Sunny", "sun"
    return "Partly cloudy", "partly"


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/predict")
def predict():
    try:
        month = int(request.json["month"])
        humidity = float(request.json["humidity"])
        pressure = float(request.json["pressure"])
        wind = float(request.json["wind"])
        cloud = float(request.json["cloud"])
    except (KeyError, TypeError, ValueError):
        return jsonify({"error": "Please provide valid weather values."}), 400

    if not 1 <= month <= 12:
        return jsonify({"error": "Month must be between 1 and 12."}), 400
    if not 0 <= humidity <= 100 or not 0 <= cloud <= 100:
        return jsonify({"error": "Humidity and cloud cover must be between 0 and 100."}), 400
    if not 800 <= pressure <= 1100 or wind < 0:
        return jsonify({"error": "Please enter a valid pressure and wind speed."}), 400

    features = pd.DataFrame([{
        "month": month,
        "humidity": humidity,
        "pressure": pressure,
        "wind": wind,
        "cloud": cloud,
    }])
    temperature = round(float(models["temperature_model"].predict(features)[0]), 1)
    rain_probability = round(float(models["rain_model"].predict(features)[0]), 1)
    rain_probability = max(0, min(100, rain_probability))
    condition, icon = weather_condition(rain_probability, cloud)

    feels_like = round(temperature - wind * 0.04 + max(humidity - 60, 0) * 0.025, 1)
    return jsonify({
        "temperature": temperature,
        "feels_like": feels_like,
        "rain_probability": rain_probability,
        "condition": condition,
        "icon": icon,
    })


@app.get("/api/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
