import numpy as np
import pandas as pd
from pathlib import Path
from joblib import dump
from sklearn.ensemble import RandomForestRegressor

SEASON_BASE = {1: 2, 2: 6, 3: 13, 4: 18, 5: 23, 6: 27}


def generate_weather_data(rows=2400, seed=42):
    rng = np.random.default_rng(seed)
    month = rng.integers(1, 7, rows)
    humidity = rng.uniform(30, 95, rows)
    pressure = rng.uniform(990, 1035, rows)
    wind = rng.uniform(2, 35, rows)
    cloud = rng.uniform(0, 100, rows)

    temperature = (
        np.array([SEASON_BASE[value] for value in month])
        + humidity * 0.055
        - cloud * 0.035
        - wind * 0.04
        + (pressure - 1013) * 0.08
        + rng.normal(0, 2.2, rows)
    )
    rain_probability = np.clip(
        8 + humidity * 0.65 + cloud * 0.42 + wind * 0.12
        - (pressure - 990) * 0.18
        + rng.normal(0, 8, rows),
        2,
        98,
    )
    return pd.DataFrame({
        "month": month,
        "humidity": humidity,
        "pressure": pressure,
        "wind": wind,
        "cloud": cloud,
        "temperature": temperature,
        "rain_probability": rain_probability,
    })


def train_models():
    data = generate_weather_data()
    features = ["month", "humidity", "pressure", "wind", "cloud"]
    X = data[features]

    temperature_model = RandomForestRegressor(n_estimators=150, random_state=42)
    rain_model = RandomForestRegressor(n_estimators=150, random_state=42)
    temperature_model.fit(X, data["temperature"])
    rain_model.fit(X, data["rain_probability"])

    model_dir = Path(__file__).parent / "models"
    model_dir.mkdir(exist_ok=True)
    dump({
        "temperature_model": temperature_model,
        "rain_model": rain_model,
        "features": features,
    }, model_dir / "weather_models.joblib")
    return temperature_model, rain_model


if __name__ == "__main__":
    train_models()
    print("Weather models trained successfully.")
