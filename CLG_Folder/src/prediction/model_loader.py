# src/prediction/model_loader.py

import joblib
from pathlib import Path

# Base directory (CLG_Folder)
BASE_DIR = Path(__file__).resolve().parents[2]

# UEBA model path (college project)
UEBA_MODEL_PATH = BASE_DIR / "models" / "ueba" / "ueba_isolation_forest.pkl"


def load_ueba_model():
    """
    Safely load UEBA Isolation Forest model.
    Returns None if model is missing (cold start supported).
    """
    if UEBA_MODEL_PATH.exists():
        try:
            return joblib.load(str(UEBA_MODEL_PATH))
        except Exception as e:
            print(f"⚠ Failed to load UEBA model: {e}")
            return None
    else:
        print("⚠ UEBA model not found, running in rule-based mode")
        return None
