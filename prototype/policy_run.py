from rules_check import evaluate
from labeling import DROPOUT, label_readings, smoothed_running_runs, fires_on_sustained_low, threshold_input
from rule_config import SMOOTHED_COUNT, SMOOTHED_LIMIT, WINDOW_READINGS

def _window_timestamps(smoothed_runs, start, length):
    """Timestamps of the readings behind the streak that starts at `start`."""
    for series in smoothed_runs:
        for i, (ts, _) in enumerate(series):
            if ts == start:
                return [t for t, _ in series[i : i + length]]
    return []

def run_smoothed_threshold(flow_rows, power_rows,
                           limit=SMOOTHED_LIMIT,
                           count=SMOOTHED_COUNT,
                           window=WINDOW_READINGS):
    """Rule 1: running average below `limit` for `count` readings in a row, with dropout evidence."""
    labeled = label_readings(flow_rows, power_rows)
    smoothed = smoothed_running_runs(labeled, window=window)
    streak = fires_on_sustained_low(smoothed, limit, count)
    if streak is None:
        return {"fired": False, "reason": "no sustained low running average"}
    start, length = streak
    dropout_ts = {ts for ts, label, _ in labeled if label == DROPOUT}
    window_ts = _window_timestamps(smoothed, start, length)
    dropout_in_window = sum(1 for ts in window_ts if ts in dropout_ts)
    result = {
        "fired": True,
        "reason": f"running average below {limit} for {length} readings in a row",
        "evidence_start": start,
        "evidence_length": length,
        "dropout_readings_in_window": dropout_in_window,
    }
    if window_ts and dropout_in_window == len(window_ts):
        result["note"] = "all evidence readings are dropout-tagged: flow was zero or missing while power was on; check the flow sensor"
    elif dropout_in_window:
        result["note"] = "some evidence readings are dropout-tagged: flow was zero or missing while power was on; check the flow sensor"
    return result


def run_threshold_rule(rule, flow_rows, power_rows):
    """Label readings, blank the non-running ones, then apply the threshold rule."""
    labeled = label_readings(flow_rows, power_rows)
    return evaluate(rule, threshold_input(labeled))