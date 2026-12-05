from servers.iot import main as iot
from history_adapter import fetch_all_observations, observations_to_readings

ASSET = "Chiller 6"
SITE = "MAIN"
START = "2020-06-01T00:00:00"
END = "2020-07-01T00:00:00"
FLOW = "Chiller 6 Condenser Water Flow"
POWER = "Chiller 6 Power Input"

observations = fetch_all_observations(
    iot.history, SITE, ASSET, [FLOW, POWER], START, END
)
extent = iot.stream_extent(site_name=SITE, asset_id=ASSET, start=START, end=END)

print("fetched:", len(observations))
print("stream_extent total:", extent.total_records)
print("match:", len(observations) == extent.total_records)
print("first:", observations[0]["timestamp"], "last:", observations[-1]["timestamp"])

flow = observations_to_readings(observations, FLOW)
print("flow gaps (None):", sum(1 for _, v in flow if v is None))