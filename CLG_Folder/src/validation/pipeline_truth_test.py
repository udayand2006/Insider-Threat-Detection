"""
PIPELINE TRUTH TEST
Authoritative end-to-end validation script

Validates:
- Real data ingestion from F:\AI_Data
- Mixed format support (CSV + XLSX)
- ML orchestration
- Correlation engine dependency
"""

import os
import sys
import pandas as pd
from datetime import datetime

# -------------------------------
# PATH FIX (so `src.*` imports work)
# -------------------------------
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

# -------------------------------
# CONFIG
# -------------------------------
BASE_PATH = r"F:\AI_Data\processed"
MODULES = ["ids", "iot", "ueba", "cloud", "CICIDS2017_Clean"]
MIN_ROWS = 100

print("\n================ PIPELINE TRUTH TEST ================\n")

# -------------------------------
# TEST 1: DATA SOURCE CHECK
# -------------------------------
print("[TEST 1] Verifying data source...")

assert os.path.exists(BASE_PATH), f"❌ Base path not found: {BASE_PATH}"

found_modules = os.listdir(BASE_PATH)
print("Modules found:", found_modules)

for m in MODULES:
    assert m in found_modules, f"❌ Missing module folder: {m}"

print("✅ Data source verified")

# -------------------------------
# TEST 2: LOAD REAL DATA (WINDOWS-SAFE)
# -------------------------------
print("\n[TEST 2] Loading real datasets safely...")

all_data = []

for module in MODULES:
    module_path = os.path.join(BASE_PATH, module)
    print(f"\nScanning module: {module_path}")

    if not os.path.exists(module_path):
        print(f"⚠ Missing module folder: {module}")
        continue

    for root, _, files in os.walk(module_path):
        for file in files:
            file_path = os.path.join(root, file)
            ext = file.lower()

            try:
                if ext.endswith(".csv"):
                    df = pd.read_csv(
                        file_path,
                        encoding="utf-8",
                        engine="python",     # Windows-safe
                        sep=",",
                        on_bad_lines="skip"
                    )

                elif ext.endswith(".xlsx"):
                    df = pd.read_excel(
                        file_path,
                        engine="openpyxl"
                    )


                else:
                    continue

                print(f"→ Found {len(df)} rows in {file_path}")

                if len(df) < MIN_ROWS:
                    print("  Skipped (too small)")
                    continue

                df["__MODULE__"] = module
                df["__SOURCE_FILE__"] = file
                all_data.append(df)

                print("  ✔ Loaded")

            except Exception as e:
                print(f"  ❌ Failed to load {file_path}: {e}")

print(f"\nDatasets loaded: {len(all_data)}")

assert len(all_data) > 0, (
    "❌ No datasets loaded.\n"
    "This indicates an OS-level or pandas engine issue."
)

df_all = pd.concat(all_data, ignore_index=True)
print(f"✅ Total rows loaded: {len(df_all)}")


# -------------------------------
# TEST 3: TRACE ID
# -------------------------------
TRACE_ID = f"TUSHAR_TRACE_{datetime.now().strftime('%H%M%S')}"
df_all["TRACE_ID"] = TRACE_ID
print(f"\n[TEST 3] TRACE_ID injected: {TRACE_ID}")

# -------------------------------
# TEST 4: ML ORCHESTRATION
# -------------------------------
print("\n[TEST 4] ML anomaly detection check (unified pipeline)...")

from src.prediction.ml_entrypoint import run_ml_pipeline

df_all = run_ml_pipeline(df_all)

assert "anomaly_score" in df_all.columns, "❌ anomaly_score missing after ML"

print("✅ ML orchestration ACTIVE")

# -------------------------------
# TEST 5: CORRELATION ENGINE
# -------------------------------
print("\n[TEST 5] Correlation engine check...")

from src.correlation.correlation_engine import correlate_events


corr_df = correlate_events(df_all)

assert "risk_score" in corr_df.columns, "❌ risk_score missing"
assert "TRACE_ID" in corr_df.columns, "❌ TRACE_ID lost during correlation"

print("✅ Correlation engine ACTIVE")

# -------------------------------
# FINAL VERDICT
# -------------------------------
print("\n================ FINAL VERDICT ================\n")
print("✔ Data ingestion      : REAL (F drive)")
print("✔ ML pipeline         : REAL")
print("✔ Correlation engine  : REAL")
print("✔ End-to-end flow     : VERIFIED")

print("\n🔥 YOUR PROJECT IS ON THE RIGHT PATH")
