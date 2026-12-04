import pandas as pd
import numpy as np
import os

from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import MinMaxScaler

# ===============================
# PATH CONFIG
# ===============================
BASE_PATH = "F:/AI_Data"

DATA_PATH = f"{BASE_PATH}/processed/ueba/cert_ueba_ml_ready.csv"
IF_PATH = f"{BASE_PATH}/logs/inference/ueba_user_risk_scores.csv"

LOF_OUTPUT = f"{BASE_PATH}/logs/inference/ueba_lof_scores.csv"
OVERLAP_OUTPUT = f"{BASE_PATH}/logs/inference/ueba_if_lof_overlap.csv"

os.makedirs(f"{BASE_PATH}/logs/inference", exist_ok=True)

# ===============================
# LOAD DATA
# ===============================
data = pd.read_csv(DATA_PATH)
if_scores = pd.read_csv(IF_PATH)

# ===============================
# FEATURE SELECTION
# ===============================
feature_cols = [
    col for col in data.columns
    if col not in ["user", "label"]
]

X = data[feature_cols]

# ===============================
# LOF MODEL
# ===============================
lof = LocalOutlierFactor(
    n_neighbors=20,
    contamination=0.05,
    novelty=False
)

lof_flag = lof.fit_predict(X)           # -1 = anomaly
lof_score_raw = -lof.negative_outlier_factor_

# ===============================
# NORMALIZE LOF SCORE (0–100)
# ===============================
scaler = MinMaxScaler(feature_range=(0, 100))
lof_risk_score = scaler.fit_transform(
    lof_score_raw.reshape(-1, 1)
).flatten()

# ===============================
# LOF RESULT FRAME
# ===============================
lof_df = pd.DataFrame({
    "user": data["user"],
    "lof_flag": lof_flag,
    "lof_risk_score": lof_risk_score.round(2)
})

lof_df.to_csv(LOF_OUTPUT, index=False)

# ===============================
# IF + LOF OVERLAP (HIGH CONFIDENCE)
# ===============================
merged = if_scores.merge(lof_df, on="user")

high_confidence = merged[
    (merged["anomaly_flag"] == -1) &
    (merged["lof_flag"] == -1)
].sort_values("risk_score", ascending=False)

high_confidence.to_csv(OVERLAP_OUTPUT, index=False)

print("✅ LOF ANALYSIS COMPLETE")
print("Saved LOF scores →", LOF_OUTPUT)
print("Saved IF + LOF overlap →", OVERLAP_OUTPUT)

print("\n🔥 HIGH-CONFIDENCE INSIDER CANDIDATES:")
print(high_confidence[["user", "risk_score", "lof_risk_score"]].head())
