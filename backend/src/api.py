from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# import fungsi ensemble
from .predict import ensemble_predict

# ======================================================
# INIT FASTAPI
# ======================================================
app = FastAPI(
    title="Weather Prediction API",
    version="1.0.0",
    description="API Prediksi Cuaca menggunakan Ensemble NN + Fuzzy + PSO"
)

# ======================================================
# CORS (WAJIB UNTUK REACT)
# ======================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # saat development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ======================================================
# SCHEMA INPUT
# ======================================================
class WeatherInput(BaseModel):
    tavg: float   # suhu rata-rata
    rh: float     # kelembaban
    ws: float     # kecepatan angin

# ======================================================
# UTIL: INTERPRETASI HASIL
# ======================================================
def interpret_weather(value: float) -> str:
    """
    Mengubah nilai numerik menjadi kategori cuaca
    """
    if value < 1:
        return "Tidak Hujan"
    elif value < 5:
        return "Hujan Ringan"
    elif value < 20:
        return "Hujan Sedang"
    else:
        return "Hujan Lebat"

# ======================================================
# ROOT ENDPOINT
# ======================================================
@app.get("/")
def root():
    return {
        "message": "Weather Prediction API is running",
        "model": "Ensemble NN + Fuzzy + PSO"
    }

# ======================================================
# PREDICT ENDPOINT
# ======================================================
@app.post("/predict")
def predict_weather(data: WeatherInput):
    """
    Endpoint utama prediksi cuaca
    """
    # hitung prediksi
    prediction = ensemble_predict(
        tavg=data.tavg,
        rh=data.rh,
        ws=data.ws
    )

    # interpretasi hasil
    label = interpret_weather(prediction)

    return {
        "prediction": round(prediction, 2),
        "label": label
    }
