import pytest
from rules_check import Rule, evaluate

RULE = Rule(
    name="flow_low",
    metric="condenser_water_flow",
    op="<",
    threshold=10.0,
    min_consecutive=3,
    action="create_work_order",
)


def test_fires_after_sustained_breach():
    readings = [(1, 12), (2, 9), (3, 8), (4, 7)]
    decision = evaluate(RULE, readings)
    assert decision.fired is True
    assert len(decision.evidence) == 3


def test_does_not_fire_on_short_blip():
    readings = [(1, 9), (2, 9), (3, 12), (4, 9), (5, 9)]
    assert evaluate(RULE, readings).fired is False


def test_missing_data_breaks_the_streak():
    readings = [(1, 9), (2, None), (3, 9), (4, 9)]
    assert evaluate(RULE, readings).fired is False


def test_unknown_operator_is_rejected():
    with pytest.raises(ValueError):
        Rule("bad", "x", "==", 1.0, 1, "create_work_order")