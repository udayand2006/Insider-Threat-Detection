"""
Correlation Engine
Entry point for correlation + risk scoring
"""

from src.correlation.adapters import df_to_events
from src.correlation.rules.temporal import temporal_correlation
from src.correlation.incident_builder import build_incidents
from src.correlation.risk_engine import compute_risk_scores


def correlate_events(df):
    """
    Input  : ML output DataFrame
    Output : DataFrame with risk_score
    """

    # -------------------------------
    # ADAPT ML OUTPUT → EVENTS
    # -------------------------------
    events = df_to_events(df)

    if not events:
        raise RuntimeError("No events generated for correlation")

    # -------------------------------
    # TEMPORAL CORRELATION
    # -------------------------------
    correlated_groups = temporal_correlation(events)

    # -------------------------------
    # BUILD INCIDENT OBJECTS
    # -------------------------------
    incidents = build_incidents(correlated_groups)

    if not incidents:
        df = df.copy()
        df["risk_score"] = 0.0
        return df

    # -------------------------------
    # RISK SCORING
    # -------------------------------
    scored_incidents = compute_risk_scores(incidents)

    # -------------------------------
    # MAP INCIDENT RISK → EVENTS
    # -------------------------------
    risk_map = {}

    for incident in scored_incidents:
        for event in incident["matched_events"]:
            risk_map[event["trace_id"]] = incident.get("risk_score", 0)

    # -------------------------------
    # MERGE BACK TO DATAFRAME
    # -------------------------------
    df = df.copy()
    df["risk_score"] = df["TRACE_ID"].map(risk_map).fillna(0.0)

    return df
