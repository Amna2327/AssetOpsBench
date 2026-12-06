import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "prototype"))

from mcp.server.fastmcp import FastMCP

from freshness_check import check_freshness
from interval_check import check_interval
from iot_loader import fetch_iot_docs, readings_from_docs
from policy_run import run_smoothed_threshold
from rule_config import (
    DEFAULT_REFERENCE,
    EXPECTED_INTERVAL_SECONDS,
    FRESHNESS_LIMIT_HOURS,
    INTERVAL_TOLERANCE_SECONDS,
)

FLOW = "Condenser Water Flow"
POWER = "Power Input"

mcp = FastMCP(
    "rules",
    instructions="Evaluate the sustained flow threshold rule on Chiller 6, after freshness and sampling-interval checks.",
)


@mcp.tool(title="Evaluate Flow Threshold Rule")
def evaluate_flow_rule(asset_id: str = "Chiller 6") -> dict:
    """Decision path for the Chiller 6 flow rule. Use only to decide whether a work order is warranted.

    Runs freshness against a fixed reference time (2020-06-30T23:59:00, 24-hour
    limit), then sampling interval, then labeling, then the threshold. Returns
    fired or not with evidence, or stops early with the failed check named.

    Do not use this for questions about past data. For history, use the
    history tool, which applies no freshness check.
    """
    docs = fetch_iot_docs(asset_id)
    flow = readings_from_docs(docs, asset_id, FLOW)
    power = readings_from_docs(docs, asset_id, POWER)

    observed = [ts for ts, value in flow if value is not None]
    if not observed:
        return {"fired": False, "stopped": "no flow readings", "reason": "no data"}

    freshness = check_freshness(max(observed), DEFAULT_REFERENCE, FRESHNESS_LIMIT_HOURS)
    if not freshness.passed:
        return {"fired": False, "stopped": "freshness", "reason": freshness.reason}

    interval = check_interval(observed, EXPECTED_INTERVAL_SECONDS, INTERVAL_TOLERANCE_SECONDS)
    if not interval.passed:
        return {"fired": False, "stopped": "interval", "reason": interval.reason}

    return run_smoothed_threshold(flow, power)


def main():
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()