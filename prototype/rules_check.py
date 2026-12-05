from dataclasses import dataclass, field
from typing import Optional

ALLOWED_OPS = {">", "<"}


@dataclass(frozen=True)
class Rule:
    name: str
    metric: str             # which sensor, e.g. "condenser_water_flow"
    op: str                 # ">" or "<"
    threshold: float        # the limit
    min_consecutive: int    # the time window, counted in samples
    action: str             # e.g. "create_work_order"

    def __post_init__(self):
        if self.op not in ALLOWED_OPS:
            raise ValueError(f"unknown operator: {self.op!r}")
        if self.min_consecutive < 1:
            raise ValueError("min_consecutive must be at least 1")


@dataclass(frozen=True)
class Decision:
    fired: bool
    reason: str
    evidence: list = field(default_factory=list)


def _breaches(op, value, threshold):
    return value > threshold if op == ">" else value < threshold


def evaluate(rule, readings):
    """readings is a list of (timestamp, value); value None means missing."""
    streak = []
    for ts, value in readings:
        if value is None:
            streak = []          # missing data breaks the streak, never fires on a gap
            continue
        if _breaches(rule.op, value, rule.threshold):
            streak.append((ts, value))
            if len(streak) >= rule.min_consecutive:
                return Decision(
                    fired=True,
                    reason=f"{rule.metric} {rule.op} {rule.threshold} "
                           f"for {rule.min_consecutive} consecutive samples",
                    evidence=list(streak),
                )
        else:
            streak = []
    return Decision(fired=False, reason="no sustained breach")