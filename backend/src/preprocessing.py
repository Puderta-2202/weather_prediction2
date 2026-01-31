import pandas as pd
import numpy as np
import os

# ===============================
# PATH
# ===============================
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
INPUT_PATH = os.path.join(BASE_DIR, "dataset", "nasa_power_raw.csv")
OUTPUT_PATH = os.path.join(BASE_DIR, "dataset", "dataset_clean.csv")

# ===============================
# LOAD DATA (NASA POWER)
# ===============================
# Cari baris header sebenarnya
with open(INPUT_PATH, "r") as f:
    lines = f.readlines()

header_row = None
for i, line in enumerate(lines):
    if line.startswith("YEAR"):
        header_row = i
        break

if header_row is None:
    raise ValueError("Header YEAR tidak ditemukan")

print("Header ditemukan di baris ke-", header_row + 1)

df = pd.read_csv(INPUT_PATH, skiprows=header_row)

print("Kolom terdeteksi:", df.columns.tolist())

# ===============================
# VALIDASI KOLOM WAJIB
# ===============================
required_cols = ["YEAR", "DOY", "T2M", "RH2M", "WS2M", "PRECTOTCORR"]
for col in required_cols:
    if col not in df.columns:
        raise ValueError(f"Kolom wajib tidak ditemukan: {col}")

# ===============================
# BUAT TANGGAL
# ===============================
df["Tanggal"] = pd.to_datetime(df["YEAR"].astype(str), format="%Y") + \
                pd.to_timedelta(df["DOY"] - 1, unit="D")

# ===============================
# PILIH & RENAME KOLOM
# ===============================
df = df[[
    "Tanggal",
    "T2M",
    "RH2M",
    "WS2M",
    "PRECTOTCORR"
]]

df.columns = ["Tanggal", "TAVG", "RH", "WS", "RR"]

# ===============================
# BERSIHKAN NILAI INVALID NASA
# ===============================
invalid_values = [-999, -999.0, -9999, -9999.0]

for col in ["TAVG", "RH", "WS", "RR"]:
    df[col] = df[col].replace(invalid_values, np.nan)

# Hapus NaN
df = df.dropna()

# ===============================
# FILTER NILAI REALISTIS (INDONESIA)
# ===============================
df = df[
    (df["TAVG"] >= 15) & (df["TAVG"] <= 40) &
    (df["RH"] >= 30) & (df["RH"] <= 100) &
    (df["WS"] >= 0) & (df["WS"] <= 20) &
    (df["RR"] >= 0) & (df["RR"] <= 300)
]

# Reset index
df = df.reset_index(drop=True)

# ===============================
# SIMPAN DATASET BERSIH
# ===============================
df.to_csv(OUTPUT_PATH, index=False)

# ===============================
# INFO
# ===============================
print("✅ PREPROCESSING BERHASIL")
print("Jumlah data bersih:", len(df))
print(df.head())
print(f"Dataset disimpan di: {OUTPUT_PATH}")
