import pandas as pd
import os

# ===============================
# PATH DASAR
# ===============================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")

INPUT_FILE = os.path.join(DATASET_DIR, "dataset_clean.csv")
TRAIN_FILE = os.path.join(DATASET_DIR, "train.csv")
TEST_FILE  = os.path.join(DATASET_DIR, "test.csv")

# ===============================
# LOAD DATA
# ===============================
df = pd.read_csv(INPUT_FILE)

# Pastikan urut waktu
df = df.sort_values("Tanggal").reset_index(drop=True)

# ===============================
# SPLIT 80% / 20%
# ===============================
split_index = int(len(df) * 0.8)

train_df = df.iloc[:split_index]
test_df  = df.iloc[split_index:]

# ===============================
# SIMPAN KE FILE
# ===============================
train_df.to_csv(TRAIN_FILE, index=False)
test_df.to_csv(TEST_FILE, index=False)

# ===============================
# INFO
# ===============================
print("✅ Split data selesai & disimpan")
print("Total data :", len(df))
print("Train data :", len(train_df))
print("Test data  :", len(test_df))
print(f"📁 Train file: {TRAIN_FILE}")
print(f"📁 Test file : {TEST_FILE}")
