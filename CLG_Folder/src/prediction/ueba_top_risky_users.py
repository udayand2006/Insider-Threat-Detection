import pandas as pd
import os

# ===============================
# PATH CONFIG
# ===============================
BASE_PATH = "F:/AI_Data"

INPUT_PATH = f"{BASE_PATH}/logs/inference/ueba_user_risk_scores.csv"
OUTPUT_DIR = f"{BASE_PATH}/logs/dashboard"
OUTPUT_PATH = f"{OUTPUT_DIR}/top_10_risky_users.csv"

# ===============================
# ENSURE OUTPUT DIR EXISTS
# ===============================
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ===============================
# LOAD UEBA RESULTS
# ===============================
df = pd.read_csv(INPUT_PATH)

# ===============================
# SORT BY RISK SCORE
# ===============================
df_sorted = df.sort_values(by="risk_score", ascending=False)

# ===============================
# TOP 10 RISKY USERS
# ===============================
top_10 = df_sorted.head(10)

# ===============================
# SAVE REPORT
# ===============================
top_10.to_csv(OUTPUT_PATH, index=False)

print("✅ TOP-10 RISKY USERS REPORT GENERATED")
print("Saved to →", OUTPUT_PATH)

print("\n🔥 HIGH-RISK USERS PREVIEW:")
print(top_10[["user", "risk_score", "risk_level"]])
