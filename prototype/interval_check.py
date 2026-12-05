from dataclasses import dataclass
from datetime import datetime
from statistics import median


@dataclass(frozen=True)
class IntervalDecision:
    passed: bool
    reason: str
    median_gap_seconds: float | None = None


def check_interval(timestamps, expected_seconds, tolerance_seconds):
    """Pass only if the median gap between readings matches the expected interval.

    timestamps: ISO 8601 strings, in any order.
    expected_seconds: the spacing the rules assume, e.g. 900 for 15 minutes.
    tolerance_seconds: how far the median gap may drift from expected.

    The median is used instead of the mean, so one long outage does not make
    a regular stream look irregular.
    """
    if expected_seconds <= 0 or tolerance_seconds < 0:
        raise ValueError("expected_seconds must be positive and tolerance non-negative")
    times = sorted(datetime.fromisoformat(t) for t in timestamps)
    if len(times) < 2:
        return IntervalDecision(False, "not enough readings to measure an interval")
    gaps = [(b - a).total_seconds() for a, b in zip(times, times[1:])]
    med = median(gaps)
    if abs(med - expected_seconds) <= tolerance_seconds:
        return IntervalDecision(
            True, f"median gap {med:.0f}s matches expected {expected_seconds}s", med
        )
    return IntervalDecision(
        False, f"median gap {med:.0f}s does not match expected {expected_seconds}s", med
    )