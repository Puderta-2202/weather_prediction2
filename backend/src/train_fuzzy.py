import numpy as np
import pandas as pd
import os
from sklearn.metrics import mean_squared_error, mean_absolute_error
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# ===============================
# PATH
# ===============================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")

# ===============================
# LOAD DATA (TEST SET)
# ===============================
test_df = pd.read_csv(os.path.join(DATASET_DIR, "test.csv"))

X_test = test_df[["TAVG", "RH", "WS"]].values
y_true = test_df["RR"].values

# ===============================
# FUZZY VARIABLES
# ===============================
TAVG = ctrl.Antecedent(np.arange(20, 36, 0.1), "TAVG")
RH   = ctrl.Antecedent(np.arange(50, 101, 1), "RH")
WS   = ctrl.Antecedent(np.arange(0, 6.1, 0.1), "WS")
RR   = ctrl.Consequent(np.arange(0, 101, 1), "RR")

# ===============================
# MEMBERSHIP FUNCTIONS
# ===============================
TAVG["dingin"] = fuzz.trimf(TAVG.universe, [20, 20, 26])
TAVG["normal"] = fuzz.trimf(TAVG.universe, [24, 27, 30])
TAVG["panas"]  = fuzz.trimf(TAVG.universe, [28, 35, 35])

RH["rendah"]   = fuzz.trimf(RH.universe, [50, 50, 75])
RH["sedang"]   = fuzz.trimf(RH.universe, [70, 85, 95])
RH["tinggi"]   = fuzz.trimf(RH.universe, [90, 100, 100])

WS["lemah"]    = fuzz.trimf(WS.universe, [0, 0, 2])
WS["sedang"]   = fuzz.trimf(WS.universe, [1.5, 3, 4.5])
WS["kuat"]     = fuzz.trimf(WS.universe, [4, 6, 6])

RR["ringan"]   = fuzz.trimf(RR.universe, [0, 0, 20])
RR["sedang"]   = fuzz.trimf(RR.universe, [10, 30, 50])
RR["lebat"]    = fuzz.trimf(RR.universe, [40, 100, 100])

# ===============================
# RULE BASE (LENGKAP & AMAN)
# ===============================
rules = [
    ctrl.Rule(RH["tinggi"] & WS["sedang"], RR["lebat"]),
    ctrl.Rule(RH["tinggi"] & TAVG["normal"], RR["sedang"]),
    ctrl.Rule(RH["sedang"] & WS["sedang"], RR["sedang"]),
    ctrl.Rule(RH["rendah"], RR["ringan"]),
    ctrl.Rule(TAVG["panas"] & RH["rendah"], RR["ringan"]),

    # RULE TAMBAHAN (ANTI ERROR)
    ctrl.Rule(RH["sedang"] & WS["lemah"], RR["ringan"]),
    ctrl.Rule(TAVG["normal"], RR["sedang"])
]

# ===============================
# SISTEM FUZZY
# ===============================
rain_ctrl = ctrl.ControlSystem(rules)

# ===============================
# PREDIKSI (AMAN)
# ===============================
y_pred = []

for x in X_test:
    # Reset simulator SETIAP DATA
    rain_sim = ctrl.ControlSystemSimulation(rain_ctrl)

    rain_sim.input["TAVG"] = x[0]
    rain_sim.input["RH"]   = x[1]
    rain_sim.input["WS"]   = x[2]

    rain_sim.compute()

    # CEK OUTPUT (INI KUNCI UTAMA)
    if "RR" in rain_sim.output:
        y_pred.append(rain_sim.output["RR"])
    else:
        # fallback → hujan ringan
        y_pred.append(0.0)

y_pred = np.array(y_pred)

# ===============================
# EVALUASI
# ===============================
rmse = np.sqrt(mean_squared_error(y_true, y_pred))
mae  = mean_absolute_error(y_true, y_pred)

print("✅ FUZZY LOGIC EVALUATION")
print("RMSE:", round(rmse, 4))
print("MAE :", round(mae, 4))
# ===============================
# SIMPAN PREDIKSI FUZZY
# ===============================
np.save(os.path.join(BASE_DIR, "model", "pred_fuzzy.npy"), y_pred)

print("📦 Prediksi Fuzzy disimpan")
