import pandas as pd
import numpy as np
import os

# ===============================
# PATH CONFIG
# ===============================
BASE_PATH = "F:/AI_Data"

DATA_PATH = f"{BASE_PATH}/processed/ueba/cert_ueba_ml_ready.csv"
RISK_PATH = f"{BASE_PATH}/logs/inference/ueba_user_risk_scores.csv"
OUTPUT_PATH = f"{BASE_PATH}/logs/inference/ueba_explanations.csv"

os.makedirs(f"{BASE_PATH}/logs/inference", exist_ok=True)

# ===============================
# LOAD DATA
# ===============================
data = pd.read_csv(DATA_PATH)
risk = pd.read_csv(RISK_PATH)

# ===============================
# MERGE RISK INFO
# ===============================
df = data.merge(
    risk[["user", "risk_score", "risk_level"]],
    on="user",
    how="left"
)

# ===============================
# FILTER HIGH-RISK USERS
# ===============================
high_risk_users = df[df["risk_level"] == "High-Risk"]

# ===============================
# FEATURE COLUMNS
# ===============================
feature_cols = [
    col for col in df.columns
    if col not in ["user", "label", "risk_score", "risk_level"]
]

# ===============================
# POPULATION BASELINE
# ===============================
mean = df[feature_cols].mean()
std = df[feature_cols].std().replace(0, 1e-6)

# ===============================
# EXPLAINABILITY LOGIC
# ===============================
explanations = []

for _, row in high_risk_users.iterrows():
    user_id = row["user"]
    
    deviations = ((row[feature_cols] - mean) / std).abs()
    top_features = deviations.sort_values(ascending=False).head(3)

    for feature, score in top_features.items():
        explanations.append({
            "user": user_id,
            "feature": feature,
            "deviation_score": round(score, 2),
            "risk_level": row["risk_level"]
        })

# ===============================
# SAVE EXPLANATIONS
# ===============================
explain_df = pd.DataFrame(explanations)
explain_df.to_csv(OUTPUT_PATH, index=False)

print("✅ UEBA EXPLAINABILITY GENERATED")
print("Saved to →", OUTPUT_PATH)
print("\n🔥 SAMPLE EXPLANATIONS:")
print(explain_df.head())
