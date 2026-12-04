from typing import List, Dict


def cross_domain_correlation(events: List[Dict]) -> List[Dict]:
    """
    Detects multi-source attacks (UEBA + IDS + Cloud, etc.)
    """
    sources = set(e["source"] for e in events)
    event_types = set(e["event_type"] for e in events)

    incidents = []

    # Credential Compromise Pattern
    if (
        "ueba" in sources
        and "cloud" in sources
        and "ids" in sources
    ):
        incidents.append({
            "incident_type": "Credential Compromise",
            "matched_events": events,
            "base_risk": 70
        })

    # Insider Threat Pattern
    if (
        "behavior_anomaly" in event_types
        and "data_exfiltration" in event_types
    ):
        incidents.append({
            "incident_type": "Insider Threat",
            "matched_events": events,
            "base_risk": 65
        })

    return incidents
