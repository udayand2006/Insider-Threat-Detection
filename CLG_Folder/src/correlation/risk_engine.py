from typing import Dict, List


def calculate_risk(incident: Dict) -> Dict:
    """
    Calculates final risk score and severity for an incident
    """

    events: List[Dict] = incident["matched_events"]

    avg_severity = sum(e["severity"] for e in events) / len(events)
    avg_confidence = sum(e["confidence"] for e in events) / len(events)
    source_count = len(set(e["source"] for e in events))
    event_count = len(events)

    # Deterministic explainable formula
    risk_score = (
        (avg_severity * 10) +
        (avg_confidence * 20) +
        (source_count * 10) +
        (event_count * 5) +
        incident.get("base_risk", 0)
    )

    risk_score = min(int(risk_score), 100)

    if risk_score >= 81:
        severity = "CRITICAL"
    elif risk_score >= 61:
        severity = "HIGH"
    elif risk_score >= 31:
        severity = "MEDIUM"
    else:
        severity = "LOW"

    incident["risk_score"] = risk_score
    incident["severity"] = severity

    return incident

# ---- STANDARDIZED ENTRY POINT ----
def compute_risk_scores(incidents):
    """
    Wrapper to standardize risk engine interface
    Accepts a list of incidents and returns updated incidents
    """
    return [calculate_risk(incident) for incident in incidents]
