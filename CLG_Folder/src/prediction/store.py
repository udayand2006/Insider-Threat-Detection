# src/prediction/store.py
from collections import deque

IDS_RESULTS = deque(maxlen=200)
UEBA_RESULTS = deque(maxlen=200)
IOT_RESULTS = deque(maxlen=200)
CLOUD_RESULTS = deque(maxlen=200)
