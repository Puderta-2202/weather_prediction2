import numpy as np
import joblib
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, "model")

# ===============================
# LOAD MODEL
# ===============================
nn_model = joblib.load(os.path.join(MODEL_DIR, "nn_model.pkl"))
scaler_X = joblib.load(os.path.join(MODEL_DIR, "scaler_X.pkl"))
scaler_y = joblib.load(os.path.join(MODEL_DIR, "scaler_y.pkl"))

pred_fuzzy = np.load(os.path.join(MODEL_DIR, "pred_fuzzy.npy"))
pred_pso   = np.load(os.path.join(MODEL_DIR, "pred_pso.npy"))

# ===============================
# ENSEMBLE FUNCTION
# ===============================
def ensemble_predict(tavg, rh, ws):
    X = np.array([[tavg, rh, ws]])
    X_scaled = scaler_X.transform(X)

    # NN
    nn_pred_scaled = nn_model.predict(X_scaled)
    nn_pred = scaler_y.inverse_transform(nn_pred_scaled.reshape(-1, 1))[0][0]

    # Fuzzy & PSO (ambil mean sebagai pendekatan runtime)
    fuzzy_pred = np.mean(pred_fuzzy)
    pso_pred   = np.mean(pred_pso)

    # Bobot ensemble
    y_final = (
        0.3 * nn_pred +
        0.2 * fuzzy_pred +
        0.5 * pso_pred
    )

    return round(float(y_final), 2)
