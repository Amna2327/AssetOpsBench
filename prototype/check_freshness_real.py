from iot_loader import fetch_iot_docs, readings_from_docs
from freshness_check import check_freshness

ASSET = "Chiller 6"
FLOW = "Condenser Water Flow"
REFERENCE = "2020-06-30T23:59:00"
MAX_AGE_HOURS = 24

docs = fetch_iot_docs(ASSET)
rows = readings_from_docs(docs, ASSET, FLOW)
newest = max(ts for ts, value in rows if value is not None)

print("newest reading:", newest)
print(check_freshness(newest, REFERENCE, MAX_AGE_HOURS))