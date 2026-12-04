"""
Incident Builder
Converts correlated event groups into incident objects
"""


def build_incidents(correlated_groups):
    """
    Input : List[List[event]]
    Output: List[incident dict]
    """

    incidents = []

    for group in correlated_groups:
        if not group:
            continue

        incident = {
            "matched_events": group,
            "base_risk": 10   # baseline SOC risk
        }

        incidents.append(incident)

    return incidents
