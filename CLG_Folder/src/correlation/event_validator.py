"""
Unified Event Validator
-----------------------
Ensures all incoming events strictly follow the unified schema.
Bad events are rejected early to avoid false correlations.
"""

from typing import Dict
from .event_schema import REQUIRED_FIELDS


class EventValidationError(Exception):
    pass


def validate_event(event: Dict) -> bool:
    # 1. Check required fields
    missing = REQUIRED_FIELDS - event.keys()
    if missing:
        raise EventValidationError(f"Missing fields: {missing}")

    # 2. Type & range checks
    if not isinstance(event["severity"], int) or not (1 <= event["severity"] <= 10):
        raise EventValidationError("Severity must be int between 1 and 10")

    if not isinstance(event["confidence"], float) or not (0.0 <= event["confidence"] <= 1.0):
        raise EventValidationError("Confidence must be float between 0 and 1")

    if not isinstance(event["normalized_score"], (int, float)) or not (0 <= event["normalized_score"] <= 100):
        raise EventValidationError("Normalized score must be 0–100")

    if not isinstance(event["metadata"], dict):
        raise EventValidationError("Metadata must be a dictionary")

    return True
