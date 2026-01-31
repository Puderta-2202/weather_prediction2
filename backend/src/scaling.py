import pandas as pd
import os
import joblib
from sklearn.preprocessing import MinMaxScaler

# ===============================
# PATH
# ===============================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")
MODEL_DIR = os.path.join(BASE_DIR, "model")

os.makedirs(MODEL_DIR, exist_ok=True)

# ===============================
# LOAD DATA TRAIN & TEST
# ===============================
train_df = pd.read_csv(os.path.join(DATASET_DIR, "train.csv"))
test_df  = pd.read_csv(os.path.join(DATASET_DIR, "test.csv"))

# ===============================
# FITUR & TARGET
# ===============================
X_train = train_df[["TAVG", "RH", "WS"]]
y_train = train_df["RR"]

X_test = test_df[["TAVG", "RH", "WS"]]
y_test = test_df["RR"]

# ===============================
# SCALING
# ===============================
scaler_X = MinMaxScaler()
scaler_y = MinMaxScaler()

X_train_scaled = scaler_X.fit_transform(X_train)
X_test_scaled  = scaler_X.transform(X_test)

y_train_scaled = scaler_y.fit_transform(y_train.values.reshape(-1,1))
y_test_scaled  = scaler_y.transform(y_test.values.reshape(-1,1))

# ===============================
# SIMPAN SCALER
# ===============================
joblib.dump(scaler_X, os.path.join(MODEL_DIR, "scaler_X.pkl"))
joblib.dump(scaler_y, os.path.join(MODEL_DIR, "scaler_y.pkl"))

print("✅ Scaling selesai")
print("X_train_scaled shape:", X_train_scaled.shape)
print("X_test_scaled shape :", X_test_scaled.shape)
