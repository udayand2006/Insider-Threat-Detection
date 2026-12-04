"""
Enterprise-grade API response schemas.
Ensures contract consistency across all security analytics endpoints.
"""

from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime, timezone, timedelta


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


class AnomalyRecord(BaseModel):
    """Single anomalous event record."""
    anomaly_score: float = Field(..., description="Anomaly probability score [0-1]")
    timestamp: Optional[str] = Field(None, description="Event timestamp")
    source_ip: Optional[str] = Field(None, description="Source IP address")
    destination_ip: Optional[str] = Field(None, description="Destination IP address")
    protocol: Optional[str] = Field(None, description="Network protocol")
    payload_size: Optional[int] = Field(None, description="Packet payload size")
    flags: Optional[str] = Field(None, description="TCP flags")
    is_anomaly: bool = Field(default=True, description="Flagged as anomaly by model")


class AnalysisMetrics(BaseModel):
    """Core analytics metrics."""
    total_records: int = Field(..., description="Total records analyzed")
    anomalies: int = Field(..., description="Count of detected anomalies")
    anomaly_rate: float = Field(..., description="Anomaly rate as percentage")
    normal_records: int = Field(..., description="Count of normal records")
    processing_time_ms: float = Field(default=0.0, description="Model inference time in milliseconds")


class AnalysisResponse(BaseModel):
    """Standard response for all analytics endpoints."""
    status: str = Field(default="success", description="API status: success|error")
    timestamp: str = Field(default_factory=get_ist_timestamp, description="Response timestamp")
    
    # Core analytics
    metrics: AnalysisMetrics = Field(..., description="Analysis metrics")
    
    # Detailed results
    top_anomalies: List[AnomalyRecord] = Field(default=[], description="Top anomalous records")
    
    # Metadata
    model_name: Optional[str] = Field(None, description="ML model used")
    dataset_name: Optional[str] = Field(None, description="Dataset analyzed")
    
    class Config:
        json_schema_extra = {
            "example": {
                "status": "success",
                "timestamp": "2026-01-12T10:30:00.000000",
                "metrics": {
                    "total_records": 1000,
                    "anomalies": 45,
                    "anomaly_rate": 4.5,
                    "normal_records": 955,
                    "processing_time_ms": 234.5
                },
                "top_anomalies": [
                    {
                        "anomaly_score": 0.95,
                        "timestamp": "2026-01-12T10:15:30",
                        "source_ip": "192.168.1.100",
                        "destination_ip": "8.8.8.8",
                        "protocol": "TCP",
                        "payload_size": 5120,
                        "flags": "SYN",
                        "is_anomaly": True
                    }
                ],
                "model_name": "IsolationForest",
                "dataset_name": "ids_processed"
            }
        }


class UEBAAnalyticsResponse(BaseModel):
    """UEBA-specific response."""
    status: str = Field(default="success")
    timestamp: str = Field(default_factory=get_ist_timestamp)
    
    # UEBA metrics
    total_users: int = Field(..., description="Total users analyzed")
    high_risk_users: int = Field(..., description="Count of high-risk users (score > 70)")
    avg_risk_score: float = Field(..., description="Average risk score")
    
    top_users: List[Dict[str, Any]] = Field(default=[], description="Top risky users with scores")
    
    model_name: str = Field(default="UEBA_RiskEngine")
    dataset_name: str = Field(default="ueba_user_risk_scores")

    class Config:
        json_schema_extra = {
            "example": {
                "status": "success",
                "timestamp": "2026-01-12T10:30:00.000000",
                "total_users": 150,
                "high_risk_users": 12,
                "avg_risk_score": 45.3,
                "top_users": [
                    {"user_id": "user_042", "risk_score": 92.5, "anomaly_count": 8}
                ],
                "model_name": "UEBA_RiskEngine",
                "dataset_name": "ueba_user_risk_scores"
            }
        }


class ErrorResponse(BaseModel):
    """Standard error response."""
    status: str = Field(default="error")
    timestamp: str = Field(default_factory=get_ist_timestamp)
    error_code: str = Field(..., description="Machine-readable error code")
    error_message: str = Field(..., description="Human-readable error message")
    details: Optional[Dict[str, Any]] = Field(None, description="Additional error context")

    class Config:
        json_schema_extra = {
            "example": {
                "status": "error",
                "timestamp": "2026-01-12T10:30:00.000000",
                "error_code": "MODEL_NOT_FOUND",
                "error_message": "ML model file not found at specified path",
                "details": {"path": "AI_Data/models/ids/ids_isolation_forest.pkl"}
            }
        }
