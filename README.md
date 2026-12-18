# Weather Prediction

A machine-learning weather prediction web application built with Python, Flask, and scikit-learn.

## Features

- Predict temperature from humidity, pressure, wind speed, and season
- Estimate rain probability
- Generate a simple daily forecast
- Interactive, responsive weather dashboard
- Demonstration dataset generated locally

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open `http://localhost:5000`.

## Train separately

```bash
python train.py
```

The app automatically trains and caches the model if no saved model is present.
