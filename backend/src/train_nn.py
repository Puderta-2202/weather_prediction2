import pandas as pd
import numpy as np
import os
import joblib
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error

# ===============================
# PATH
# ===============================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")
MODEL_DIR = os.path.join(BASE_DIR, "model")

# ===============================
# LOAD DATA YANG SUDAH DI-SCALING
# ===============================
train_df = pd.read_csv(os.path.join(DATASET_DIR, "train.csv"))
test_df  = pd.read_csv(os.path.join(DATASET_DIR, "test.csv"))

scaler_X = joblib.load(os.path.join(MODEL_DIR, "scaler_X.pkl"))
scaler_y = joblib.load(os.path.join(MODEL_DIR, "scaler_y.pkl"))

X_train = scaler_X.transform(train_df[["TAVG", "RH", "WS"]])
y_train = scaler_y.transform(train_df["RR"].values.reshape(-1,1)).ravel()

X_test = scaler_X.transform(test_df[["TAVG", "RH", "WS"]])
y_test = scaler_y.transform(test_df["RR"].values.reshape(-1,1)).ravel()

# ===============================
# MODEL NEURAL NETWORK
# ===============================
model = MLPRegressor(
    hidden_layer_sizes=(10, 10),
    activation="relu",
    solver="adam",
    max_iter=2000,
    random_state=42
)

# ===============================
# TRAINING
# ===============================
model.fit(X_train, y_train)

# ===============================
# PREDIKSI & EVALUASI
# ===============================
y_pred_scaled = model.predict(X_test)
y_pred = scaler_y.inverse_transform(y_pred_scaled.reshape(-1,1))
y_true = scaler_y.inverse_transform(y_test.reshape(-1,1))

rmse = np.sqrt(mean_squared_error(y_true, y_pred))
mae  = mean_absolute_error(y_true, y_pred)

print("✅ Neural Network Training Selesai")
print("RMSE:", rmse)
print("MAE :", mae)

# ===============================
# SIMPAN MODEL
# ===============================
joblib.dump(model, os.path.join(MODEL_DIR, "nn_model.pkl"))
# ===============================
# SIMPAN PREDIKSI NN
# ===============================
np.save(os.path.join(BASE_DIR, "model", "pred_nn.npy"), y_pred)

print("📦 Prediksi NN disimpan")
