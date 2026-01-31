import numpy as np
import pandas as pd
import os
from sklearn.metrics import mean_squared_error, mean_absolute_error

# ===============================
# PATH
# ===============================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")
MODEL_DIR = os.path.join(BASE_DIR, "model")

# ===============================
# LOAD DATA
# ===============================
test_df = pd.read_csv(os.path.join(DATASET_DIR, "test.csv"))
y_true = test_df["RR"].values.ravel()

y_pred_nn    = np.load(os.path.join(MODEL_DIR, "pred_nn.npy")).ravel()
y_pred_fuzzy = np.load(os.path.join(MODEL_DIR, "pred_fuzzy.npy")).ravel()
y_pred_pso   = np.load(os.path.join(MODEL_DIR, "pred_pso.npy")).ravel()

# ===============================
# DEBUG SHAPE (WAJIB ADA)
# ===============================
print("Shape y_true   :", y_true.shape)
print("Shape NN       :", y_pred_nn.shape)
print("Shape Fuzzy    :", y_pred_fuzzy.shape)
print("Shape PSO-NN   :", y_pred_pso.shape)

# ===============================
# ENSEMBLE
# ===============================
weights = np.array([0.3, 0.2, 0.5])
weights = weights / weights.sum()

y_ensemble = (
    weights[0] * y_pred_nn +
    weights[1] * y_pred_fuzzy +
    weights[2] * y_pred_pso
)

# ===============================
# EVALUASI
# ===============================
rmse = np.sqrt(mean_squared_error(y_true, y_ensemble))
mae  = mean_absolute_error(y_true, y_ensemble)

print("\n✅ ENSEMBLE MODEL EVALUATION")
print("RMSE :", rmse)
print("MAE  :", mae)
print("Bobot:", weights)
