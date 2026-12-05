from iot_loader import fetch_iot_docs, readings_from_docs
from interval_check import check_interval

ASSET = "Chiller 6"
FLOW = "Condenser Water Flow"

docs = fetch_iot_docs(ASSET)
rows = readings_from_docs(docs, ASSET, FLOW)

# Only timestamps where flow has a value, since rule 3 handles the rest.
times = [ts for ts, value in rows if value is not None]

decision = check_interval(times, expected_seconds=900, tolerance_seconds=60)
print(decision)
print("readings used:", len(times))