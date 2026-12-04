import pandas as pd
import numpy as np
import joblib
import os

from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import MinMaxScaler

# =========================
# PATH CONFIG
# =========================
BASE_PATH = "F:/AI_Data"

DATA_PATH = f"{BASE_PATH}/processed/ueba/cert_ueba_ml_ready.csv"
MODEL_PATH = f"{BASE_PATH}/models/ueba/isolation_forest.pkl"
OUTPUT_PATH = f"{BASE_PATH}/logs/inference/ueba_user_risk_scores.csv"

# Auto-create folders
os.makedirs(f"{BASE_PATH}/models/ueba", exist_ok=True)
os.makedirs(f"{BASE_PATH}/logs/inference", exist_ok=True)

# =========================
# 1. LOAD DATA
# =========================
df = pd.read_csv(DATA_PATH)
print("Dataset shape:", df.shape)

# =========================
# 2. PRESERVE IDENTIFIERS
# =========================
user_col = "user"
cluster_col = "label"

users = df[user_col]
clusters = df[cluster_col]

# =========================
# 3. DROP NON-ML COLUMNS
# =========================
X = df.drop(columns=[user_col, cluster_col])

# =========================
# 4. ISOLATION FOREST
# =========================
iso_model = IsolationForest(
    n_estimators=300,
    contamination=0.05,
    random_state=42,
    n_jobs=-1
)

iso_model.fit(X)

# =========================
# 5. ANOMALY DETECTION
# =========================
anomaly_flag = iso_model.predict(X)
anomaly_score = iso_model.decision_function(X)

# =========================
# 6. RISK SCORING (0–100)
# =========================
scaler = MinMaxScaler(feature_range=(0, 100))
risk_score = scaler.fit_transform(
    (-anomaly_score).reshape(-1, 1)
).flatten()

# =========================
# 7. FINAL OUTPUT
# =========================
output = pd.DataFrame({
    "user": users,
    "cluster_label": clusters,
    "anomaly_flag": anomaly_flag,
    "risk_score": risk_score.round(2)
})

def risk_bucket(score):
    if score < 30:
        return "Normal"
    elif score < 60:
        return "Suspicious"
    else:
        return "High-Risk"

output["risk_level"] = output["risk_score"].apply(risk_bucket)

# =========================
# 8. SAVE RESULTS
# =========================
output.to_csv(OUTPUT_PATH, index=False)
joblib.dump(iso_model, MODEL_PATH)

print("✅ UEBA Isolation Forest Training COMPLETE")
print("Saved results →", OUTPUT_PATH)
print("Saved model   →", MODEL_PATH)
