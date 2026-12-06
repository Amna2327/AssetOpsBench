"""Run a parsed FlowRule against readings.

Every number used here comes from the rule object, which comes from the
policy text. The asset registry holds the failure modes from ASSET blocks.
"""
from freshness_check import check_freshness
from interval_check import check_interval
from policy_run import run_smoothed_threshold


def build_asset_registry(assets):
    """List of AssetStatement -> {asset name: failure modes}."""
    return {a.name: list(a.modes) for a in assets}


def failure_modes_for(registry, asset_name):
    """Failure modes declared for an asset, or [] if none."""
    return registry.get(asset_name, [])


def run_flow_rule(rule, flow_rows, power_rows, reference_time, registry=None):
    """Guards first, then the threshold. Returns a dict with 'fired' and a reason."""
    timestamps = [ts for ts, _ in flow_rows]

    for guard in rule.guards:
        if hasattr(guard, "hours"):  # freshness guard
            if not timestamps:
                return {"fired": False, "blocked_by": "freshness", "reason": "no readings"}
            decision = check_freshness(max(timestamps), reference_time, guard.hours)
            name = "freshness"
        else:  # interval guard
            decision = check_interval(timestamps, guard.seconds, guard.tolerance)
            name = "interval"
        if not decision.passed:
            return {"fired": False, "blocked_by": name, "reason": decision.reason}

    result = run_smoothed_threshold(
        flow_rows,
        power_rows,
        limit=rule.below,
        count=rule.consecutive,
        window=int(rule.window_readings),
    )
    result["rule"] = rule.name
    if result.get("fired") and registry is not None:
        result["failure_modes"] = failure_modes_for(registry, rule.asset)
    return result