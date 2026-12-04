"""
Unified Event Schema
--------------------
This schema standardizes ALL security alerts into a single format
so they can be correlated into incidents.

Used by:
- IDS
- UEBA
- IoT
- Cloud
"""

from typing import Dict, Any, TypedDict


class UnifiedEvent(TypedDict):
    # Core identity
    event_id: str
    timestamp: str

    # Source info
    source: str              # ids | ueba | iot | cloud
    entity_type: str         # user | ip | device | system
    entity_id: str

    # Event meaning
    event_type: str          # login_anomaly, port_scan, data_exfiltration
    severity: int            # 1–10 (SOC standard)
    confidence: float        # 0.0–1.0

    # Scoring
    raw_score: float
    normalized_score: float  # 0–100

    # Extra info
    metadata: Dict[str, Any]


REQUIRED_FIELDS = {
    "event_id",
    "timestamp",
    "source",
    "entity_type",
    "entity_id",
    "event_type",
    "severity",
    "confidence",
    "raw_score",
    "normalized_score",
    "metadata",
}
