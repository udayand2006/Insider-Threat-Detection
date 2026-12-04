# src/api/utils.py

"""
Shared utilities for multi-module security analytics.
Implements generic analysis pipeline for IDS, IoT, UEBA, Cloud.
"""

import pandas as pd
import joblib
import logging
from pathlib import Path
from datetime import datetime, timezone, timedelta
from typing import Dict, Any
import time

logger = logging.getLogger(__name__)


def get_ist_timestamp() -> str:
    """
    Get current timestamp formatted in India Standard Time (IST - UTC+5:30).
    Format: "Tuesday, 3 February 2026, 3:43 pm"
    """
    ist = timezone(timedelta(hours=5, minutes=30))
    now_ist = datetime.now(ist)
    # Use %d and %I then strip leading zeros (compatible with Windows)
    formatted = now_ist.strftime("%A, %d %B %Y, %I:%M %p")
    # Remove leading zeros from day and hour
    parts = formatted.split(", ")
    day_part = parts[0].replace(" 0", " ")
    time_part = parts[2].replace(" 0", " ")
    return f"{day_part}, {parts[1]}, {time_part}"


def run_generic_analysis(
    module: str,
    processed_path: str,
    model_path: str
) -> Dict[str, Any]:
    """
    Generic ML analysis pipeline for all security modules.
    
    Handles:
    - Loading preprocessed data
    - Loading trained ML model
    - Running inference (anomaly detection)
    - Computing analytics
    - Extracting top anomalies
    
    Args:
        module (str): Module name (IDS, IOT, UEBA, CLOUD)
        processed_path (str): Path to processed dataset CSV
        model_path (str): Path to trained model (joblib pickle)
    
    Returns:
        Dict[str, Any]: Standardized response with metrics and anomalies
    
    Raises:
        FileNotFoundError: If data or model files don't exist
        ValueError: If data is empty or has no numeric features
    """
    start_time = time.time()
    
    try:
        # Load and validate data
        data_path = Path(processed_path)
        if not data_path.exists():
            raise FileNotFoundError(f"{module} dataset not found: {processed_path}")
        
        df = pd.read_csv(data_path)
        
        if df.empty:
            raise ValueError(f"{module} dataset is empty")
        
        # Load model
        model_file = Path(model_path)
        if not model_file.exists():
            raise FileNotFoundError(f"{module} model not found: {model_path}")
        
        model = joblib.load(str(model_file), mmap_mode=None)
        logger.info(f"Loaded {module} model: {model_file}")
        
        # Define which features were used for training each module
        training_features = {
            "IDS": ["payload_size", "duration_sec", "packet_count", "byte_count"],
            "IOT": ["temperature", "humidity", "pressure", "power_consumption", "cpu_usage", "memory_usage"],
            "UEBA": ["login_failures", "unusual_hours", "data_access_count", "privilege_changes", "failed_auth"],
            "CLOUD": ["encryption_enabled", "public_access", "backup_count", "firewall_rules", "age_days", "cost_per_day", "access_count"]
        }
        
        # Get the correct features for this module
        features_to_use = training_features.get(module, [])
        
        if features_to_use:
            # Use only the features that were in the training set
            X = df[[col for col in features_to_use if col in df.columns]]
            
            if X.empty or len(X.columns) == 0:
                raise ValueError(f"No training features found in {module} dataset")
        else:
            # Fallback: use numeric columns excluding known non-feature columns
            X = df.select_dtypes(include="number").drop(
                columns=[col for col in ["anomaly_score", "risk_score", "uptime_hours", "session_duration"] 
                        if col in df.columns],
                errors="ignore"
            )
            
            if X.empty:
                raise ValueError(f"No numeric features found in {module} dataset")
        
        # Run inference
        predictions = model.predict(X)
        
        # Mark anomalies (Isolation Forest uses -1 for anomalies)
        df["is_anomaly"] = predictions == -1
        
        # Compute metrics
        total_records = len(df)
        anomaly_count = int((predictions == -1).sum())
        normal_count = total_records - anomaly_count
        anomaly_rate = round((anomaly_count / total_records * 100), 2) if total_records > 0 else 0.0
        
        # Extract top 10 anomalies
        anomalies_df = df[df["is_anomaly"]].head(10)
        top_anomalies = anomalies_df.to_dict("records") if not anomalies_df.empty else []
        
        processing_time_ms = round((time.time() - start_time) * 1000, 2)
        
        # Build response
        response = {
            "status": "success",
            "module": module,
            "dataset_name": data_path.stem,
            "model_name": model.__class__.__name__,
            "timestamp": get_ist_timestamp(),
            "metrics": {
                "total_records": total_records,
                "anomalies": anomaly_count,
                "normal_records": normal_count,
                "anomaly_rate": anomaly_rate,
                "processing_time_ms": processing_time_ms
            },
            "top_anomalies": top_anomalies
        }
        
        logger.info(
            f"{module} analysis complete: "
            f"{anomaly_count}/{total_records} anomalies in {processing_time_ms:.2f}ms"
        )
        
        return response
        
    except FileNotFoundError as e:
        logger.error(f"{module} file error: {str(e)}")
        return {
            "status": "error",
            "module": module,
            "error_code": "FILE_NOT_FOUND",
            "error_message": str(e),
            "timestamp": get_ist_timestamp()
        }
    except ValueError as e:
        logger.error(f"{module} validation error: {str(e)}")
        return {
            "status": "error",
            "module": module,
            "error_code": "VALIDATION_ERROR",
            "error_message": str(e),
            "timestamp": get_ist_timestamp()
        }
    except Exception as e:
        logger.exception(f"Unexpected error in {module} analysis: {str(e)}")
        return {
            "status": "error",
            "module": module,
            "error_code": "ANALYSIS_ERROR",
            "error_message": str(e),
            "timestamp": get_ist_timestamp()
        }
