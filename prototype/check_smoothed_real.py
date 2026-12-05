from collections import Counter

from iot_loader import fetch_iot_docs, readings_from_docs
from labeling import label_readings
from policy_run import run_smoothed_threshold

ASSET = "Chiller 6"
FLOW = "Condenser Water Flow"
POWER = "Power Input"

docs = fetch_iot_docs(ASSET)
flow = readings_from_docs(docs, ASSET, FLOW)
power = readings_from_docs(docs, ASSET, POWER)

labeled = label_readings(flow, power)
print("labels:", Counter(label for _, label, _ in labeled))
print(run_smoothed_threshold(flow, power))