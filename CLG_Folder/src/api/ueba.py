from fastapi import APIRouter
from .utils import run_generic_analysis
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

UEBA_DATA_PATH = BASE_DIR / "data" / "processed" / "ueba_processed.csv"


router = APIRouter(tags=["UEBA"])


@router.post("/run-analysis")
def run_ueba_analysis():
    """
    Enterprise-grade UEBA user behavior anomaly analysis.
    
    Loads preprocessed user activity data, runs ML model,
    and returns comprehensive user risk analytics.
    
    Returns:
        dict: Standardized response with metrics and top anomalies
    """
    return run_generic_analysis(
        module="UEBA",
        processed_path=str(UEBA_DATA_PATH),
        model_path=str(BASE_DIR / "models" / "ueba" / "ueba_isolation_forest.pkl")
    )
