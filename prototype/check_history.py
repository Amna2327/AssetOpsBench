import json
from servers.iot import main as iot

result = iot.history(
    site_name="MAIN",
    asset_id="Chiller 6",
    start="2020-06-01T00:00:00",
    end="2020-06-01T02:00:00",
    sensors=["Chiller 6 Condenser Water Flow"],
    limit=10,
)

print(json.dumps(result.model_dump(), indent=2, default=str))