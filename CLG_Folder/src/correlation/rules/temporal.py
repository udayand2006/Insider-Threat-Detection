from datetime import datetime, timedelta
from typing import List, Dict


TIME_WINDOW_MINUTES = 10


def temporal_correlation(events: List[Dict]) -> List[List[Dict]]:
    """
    Groups events by same entity within a short time window
    """
    correlated = []
    events = sorted(events, key=lambda e: e["timestamp"])

    for event in events:
        added = False
        event_time = datetime.fromisoformat(event["timestamp"])

        for group in correlated:
            ref_time = datetime.fromisoformat(group[0]["timestamp"])

            if (
                event["entity_id"] == group[0]["entity_id"]
                and abs((event_time - ref_time).total_seconds()) <= TIME_WINDOW_MINUTES * 60
            ):
                group.append(event)
                added = True
                break

        if not added:
            correlated.append([event])

    return correlated
