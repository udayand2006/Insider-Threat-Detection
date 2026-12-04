from datetime import datetime, timezone, timedelta
from typing import Dict
from ..event_schema import UnifiedEvent
from ..event_validator import validate_event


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


def normalize_ueba_alert(row: Dict) -> UnifiedEvent:
    event: UnifiedEvent = {
        "event_id": f"UEBA-{row.get('user')}",
        "timestamp": get_ist_timestamp(),

        "source": "ueba",
        "entity_type": "user",
        "entity_id": row["user"],

        "event_type": "behavior_anomaly",
        "severity": 7,
        "confidence": 0.85,

        "raw_score": row["risk_score"],
        "normalized_score": min(row["risk_score"], 100),

        "metadata": {
            "login_count": row.get("login_count"),
            "command_count": row.get("command_count")
        }
    }

    validate_event(event)
    return event
