const form = document.querySelector("#predictionForm");
const ranges = {
  humidity: document.querySelector("#humidity"),
  pressure: document.querySelector("#pressure"),
  wind: document.querySelector("#wind"),
  cloud: document.querySelector("#cloud")
};

function updateRangeLabels() {
  document.querySelector("#humidityValue").textContent = `${ranges.humidity.value}%`;
  document.querySelector("#pressureValue").textContent = `${ranges.pressure.value} hPa`;
  document.querySelector("#windValue").textContent = `${ranges.wind.value} km/h`;
  document.querySelector("#cloudValue").textContent = `${ranges.cloud.value}%`;
}

Object.values(ranges).forEach((range) => range.addEventListener("input", updateRangeLabels));

const icons = { sun: "☀️", partly: "🌤️", cloud: "☁️", rain: "🌧️" };

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const button = document.querySelector("#predictButton");
  const error = document.querySelector("#error");
  button.disabled = true;
  button.textContent = "Predicting...";
  error.hidden = true;

  const payload = {
    month: Number(document.querySelector("#month").value),
    humidity: Number(ranges.humidity.value),
    pressure: Number(ranges.pressure.value),
    wind: Number(ranges.wind.value),
    cloud: Number(ranges.cloud.value)
  };

  try {
    const response = await fetch("/api/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error);

    document.querySelector("#temperature").textContent = result.temperature;
    document.querySelector("#feelsLike").textContent = `${result.feels_like}°C`;
    document.querySelector("#rainChance").textContent = `${result.rain_probability}%`;
    document.querySelector("#condition").textContent = result.condition;
    document.querySelector("#weatherIcon").textContent = icons[result.icon] || "🌤️";
  } catch (err) {
    error.textContent = err.message || "Prediction failed.";
    error.hidden = false;
  } finally {
    button.disabled = false;
    button.textContent = "Predict weather";
  }
});
