import os
import pandas as pd

UEBA_DATA_PATH = r"F:/AI_Data/processed/ueba/ueba_processed.xlsx"

def load_ueba_data():
    if not os.path.exists(UEBA_DATA_PATH):
        print("⚠ UEBA data not found, skipping UEBA inference")
        return None

    # Excel → DataFrame
    return pd.read_excel(UEBA_DATA_PATH)

def run_ueba_inference(df):
    ueba_df = load_ueba_data()

    if ueba_df is None:
        df["ueba_score"] = 0.0
        return df

    # 🔽 Minimal example (replace with your real logic)
    df["ueba_score"] = 0.5

    return df
