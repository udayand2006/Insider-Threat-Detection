import os
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

def find_col(df, keywords):
    for c in df.columns:
        for k in keywords:
            if k in c.lower():
                return c
    return None




# ==============================
# CONFIG
# ==============================
RAW_DIR = r"F:\AI_Data\raw\cert_v4.2\r4.2"
OUT_DIR = r"F:\AI_Data\processed\ueba"
os.makedirs(OUT_DIR, exist_ok=True)

# ==============================
# SAFE CSV LOADER
# ==============================
def load_csv(name):
    path = os.path.join(RAW_DIR, name)
    try:
        return pd.read_csv(path, engine="python", on_bad_lines="skip")
    except Exception as e:
        print(f"❌ Failed loading {name}: {e}")
        return pd.DataFrame()

# ==============================
# TIME FEATURE BUILDER
# ==============================
def add_time_flags(df):
    if "date" not in df.columns:
        return df
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["hour"] = df["date"].dt.hour
    df["after_hours"] = ((df["hour"] < 8) | (df["hour"] > 18)).astype(int)
    return df

# ==============================
# MAIN PIPELINE
# ==============================
def main():
    print("🚀 CERT UEBA ML PIPELINE STARTED")

    # -------- LOAD --------
    logon = load_csv("logon.csv")
    file_df = load_csv("file.csv")
    email = load_csv("email.csv")
    psych = load_csv("psychometric.csv")

    # -------- TIME FEATURES --------
    logon = add_time_flags(logon)
    file_df = add_time_flags(file_df)
    email = add_time_flags(email)

    # -------- LOGON FEATURES (ROBUST) --------
    user_col = find_col(logon, ["user"])
    action_col = find_col(logon, ["action", "activity", "result", "event"])
    time_col = find_col(logon, ["date", "time", "timestamp"])

    if user_col and time_col:
        logon[time_col] = pd.to_datetime(logon[time_col], errors="coerce")
        logon["hour"] = logon[time_col].dt.hour
        logon["after_hours"] = ((logon["hour"] < 8) | (logon["hour"] > 18)).astype(int)

        def failed_count(x):
            if action_col:
                return x.astype(str).str.contains("fail", case=False).sum()
            return 0

        logon_feat = logon.groupby(user_col).agg(
            total_logins=(user_col, "count"),
            failed_logins=(action_col, failed_count if action_col else "count"),
            after_hours_logins=("after_hours", "sum")
        )

        logon_feat["failed_login_ratio"] = (
            logon_feat["failed_logins"] / logon_feat["total_logins"]
        ).fillna(0)

        logon_feat["after_hours_login_ratio"] = (
            logon_feat["after_hours_logins"] / logon_feat["total_logins"]
        ).fillna(0)
    else:
        logon_feat = pd.DataFrame()


    # -------- FILE FEATURES --------
    if "size" not in file_df.columns:
        file_df["size"] = 0

    file_feat = file_df.groupby("user").agg(
        file_events=("filename", "count"),
        total_file_size=("size", "sum"),
        after_hours_file=("after_hours", "sum")
    )

    # -------- EMAIL FEATURES --------
    email_feat = email.groupby("user").agg(
        email_count=("to", "count"),
        after_hours_email=("after_hours", "sum")
    )

    # -------- PSYCHOMETRIC (ROBUST) --------
    psych_user_col = find_col(psych, ["user", "employee", "id", "uid"])

    if psych_user_col:
        # Keep numeric psych features only
        psych_numeric = psych.select_dtypes(include=[np.number]).copy()

        # Re-attach user column
        psych_numeric[psych_user_col] = psych[psych_user_col]

        psych_numeric.set_index(psych_user_col, inplace=True)
        psych_feat = psych_numeric
    else:
        print("⚠️ Psychometric user column not found, skipping psych data")
        psych_feat = pd.DataFrame()


    # -------- MERGE ALL --------
    features = (
        logon_feat
        .join(file_feat, how="left")
        .join(email_feat, how="left")
        .join(psych_feat, how="left")
        .fillna(0)
    )

    # -------- LABEL CREATION --------
    # CERT insiders have elevated psychometric risk
    psych_cols = psych.columns

    # -------- LABEL CREATION (ROBUST) --------

    # Identify psychometric columns that actually exist after merge
    psych_cols_present = [
        c for c in features.columns
        if any(k in c.lower() for k in ["stress", "risk", "psych", "score"])
    ]

    if psych_cols_present:
        # Use psychometric signal if available
        features["label"] = (features[psych_cols_present].sum(axis=1) > 0).astype(int)
        print(f"✅ Labels created using psychometric features: {psych_cols_present}")
    else:
        # Fallback: behavior-based weak supervision
        print("⚠️ Psychometric features not found – using behavior-based labeling")

        features["label"] = (
            (features.get("failed_login_ratio", 0) > 0.3) |
            (features.get("after_hours_login_ratio", 0) > 0.4) |
            (features.get("after_hours_file", 0) > 50)
        ).astype(int)


    # -------- SCALE --------
    X = features.drop(columns=["label"])
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    final_df = pd.DataFrame(X_scaled, columns=X.columns, index=X.index)
    final_df["label"] = features["label"]

    # -------- SAVE --------
    out_path = os.path.join(OUT_DIR, "cert_ueba_ml_ready.csv")
    final_df.reset_index().to_csv(out_path, index=False)

    print("✅ CERT UEBA CLEANING COMPLETE")
    print("Saved to:", out_path)
    print("Shape:", final_df.shape)

# ==============================
if __name__ == "__main__":
    main()
