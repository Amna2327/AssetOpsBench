from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass(frozen=True)
class FreshnessDecision:
    passed: bool
    reason: str
    age_hours: float | None = None


def check_freshness(newest_timestamp, reference_time, max_age_hours):
    """Pass only if the newest reading is within max_age_hours of reference_time.

    newest_timestamp: ISO 8601 string, the newest reading's timestamp.
    reference_time: ISO 8601 string, the time this run judges freshness against.
        Passed in, never read from the clock, so results are reproducible.
    max_age_hours: the freshness limit, in hours.
    """
    if max_age_hours <= 0:
        raise ValueError("max_age_hours must be positive")
    newest = datetime.fromisoformat(newest_timestamp)
    reference = datetime.fromisoformat(reference_time)
    if (newest.tzinfo is None) != (reference.tzinfo is None):
        raise ValueError("timestamps must both include or both omit a timezone")
    age = reference - newest
    age_hours = age.total_seconds() / 3600
    if age < timedelta(0):
        return FreshnessDecision(False, "newest reading is after the reference time", age_hours)
    if age <= timedelta(hours=max_age_hours):
        return FreshnessDecision(True, f"newest reading is {age_hours:.1f}h old", age_hours)
    return FreshnessDecision(
        False, f"newest reading is {age_hours:.1f}h old, limit is {max_age_hours}h", age_hours
    )