# Single source of truth for the flow rule's parameters.
# Change a value here and every rule that uses it follows.

SMOOTHED_LIMIT = 2000.0          # one-hour average below this counts as low
SMOOTHED_COUNT = 3               # consecutive low averages needed to fire
WINDOW_READINGS = 4              # 4 readings at 15-minute spacing = one hour

FRESHNESS_LIMIT_HOURS = 24       # newest reading must be within this of the reference
DEFAULT_REFERENCE = "2020-06-30T23:59:00"

EXPECTED_INTERVAL_SECONDS = 900  # 15 minutes
INTERVAL_TOLERANCE_SECONDS = 60