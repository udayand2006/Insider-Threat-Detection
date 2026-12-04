from typing import List, Dict


KILL_CHAIN_STAGES = {
    "reconnaissance": ["port_scan"],
    "access": ["login_anomaly", "network_intrusion"],
    "lateral_movement": ["behavior_anomaly"],
    "exfiltration": ["data_exfiltration"]
}


def kill_chain_correlation(events: List[Dict]) -> List[Dict]:
    stages_detected = set()
    event_types = [e["event_type"] for e in events]

    for stage, patterns in KILL_CHAIN_STAGES.items():
        if any(p in event_types for p in patterns):
            stages_detected.add(stage)

    if len(stages_detected) >= 2:
        return [{
            "incident_type": "Kill Chain Attack",
            "stages": list(stages_detected),
            "matched_events": events,
            "base_risk": 75
        }]

    return []
