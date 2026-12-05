from labeling import label_readings, threshold_input
from rules_check import evaluate

from labeling import fires_on_sustained_low, label_readings, smoothed_running_runs

SMOOTHED_LIMIT = 2000.0
SMOOTHED_COUNT = 3


def run_smoothed_threshold(flow_rows, power_rows):
    """Rule 1 as decided: one-hour running average, below 2000 for 3 readings in a row."""
    labeled = label_readings(flow_rows, power_rows)
    smoothed = smoothed_running_runs(labeled, window=4)
    streak = fires_on_sustained_low(smoothed, SMOOTHED_LIMIT, SMOOTHED_COUNT)
    if streak is None:
        return {"fired": False, "reason": "no sustained low running average"}
    start, length = streak
    return {
        "fired": True,
        "reason": f"one-hour average below {SMOOTHED_LIMIT} for {length} readings in a row",
        "evidence_start": start,
        "evidence_length": length,
    }

def run_threshold_rule(rule, flow_rows, power_rows):
    """Label readings, blank the non-running ones, then apply the threshold rule."""
    labeled = label_readings(flow_rows, power_rows)
    return evaluate(rule, threshold_input(labeled))