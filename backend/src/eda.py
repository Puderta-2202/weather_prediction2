import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
data_path = os.path.join(BASE_DIR, "dataset", "dataset_clean.csv")

# Load data
df = pd.read_csv(data_path, parse_dates=["Tanggal"])

print("Jumlah data:", len(df))
print(df.describe())

# ===============================
# VISUALISASI
# ===============================
sns.set(style="whitegrid")

plt.figure(figsize=(10,4))
plt.plot(df["Tanggal"], df["RR"])
plt.title("Curah Hujan Harian")
plt.xlabel("Tanggal")
plt.ylabel("Curah Hujan (mm)")
plt.show()

sns.pairplot(df[["TAVG","RH","WS","RR"]])
plt.show()

plt.figure(figsize=(6,4))
sns.heatmap(df[["TAVG","RH","WS","RR"]].corr(), annot=True, cmap="coolwarm")
plt.title("Korelasi Parameter Cuaca")
plt.show()
