from policy_run import run_threshold_rule
from rules_check import Rule
from policy_run import run_smoothed_threshold

RULE = Rule("flow_low", "Condenser Water Flow", "<", 10.0, 3, "create_work_order")


def test_shutdown_zeros_do_not_fire():
    flow = [("t1", 0.0), ("t2", 0.0), ("t3", 0.0), ("t4", 0.0)]
    power = [("t1", 0.0), ("t2", 0.0), ("t3", 0.0), ("t4", 0.0)]
    assert run_threshold_rule(RULE, flow, power).fired is False


def test_dropout_zeros_fire_with_sensor_note():
    flow = [("t1", 0.0), ("t2", 0.0), ("t3", 0.0), ("t4", 0.0)]
    power = [("t1", 300.0), ("t2", 300.0), ("t3", 300.0), ("t4", 300.0)]
    assert run_threshold_rule(RULE, flow, power).fired is True


def test_sustained_low_running_flow_fires():
    flow = [("t1", 5.0), ("t2", 6.0), ("t3", 7.0)]
    power = [("t1", 100.0), ("t2", 100.0), ("t3", 100.0)]
    decision = run_threshold_rule(RULE, flow, power)
    assert decision.fired is True
    assert len(decision.evidence) == 3


def test_off_gap_breaks_the_streak():
    flow = [("t1", 5.0), ("t2", 0.0), ("t3", 6.0), ("t4", 7.0)]
    power = [("t1", 100.0), ("t2", 0.0), ("t3", 100.0), ("t4", 100.0)]
    assert run_threshold_rule(RULE, flow, power).fired is False


def test_smoothed_rule_does_not_fire_on_one_low_reading():
    flow = [("t1", 5000.0), ("t2", 100.0), ("t3", 5000.0), ("t4", 5000.0), ("t5", 5000.0)]
    power = [(ts, 100.0) for ts, _ in flow]
    assert run_smoothed_threshold(flow, power)["fired"] is False


def test_smoothed_rule_fires_on_sustained_low_running_flow():
    flow = [(f"t{i}", 1000.0) for i in range(8)]
    power = [(ts, 100.0) for ts, _ in flow]
    result = run_smoothed_threshold(flow, power)
    assert result["fired"] is True


def test_dropout_only_firing_carries_sensor_note():
    flow = [(f"t{i}", 0.0) for i in range(6)]
    power = [(f"t{i}", 300.0) for i in range(6)]
    result = run_smoothed_threshold(flow, power)
    assert result["fired"] is True
    assert "check the flow sensor" in result["note"]

def test_missing_dropout_value_does_not_crash():
    flow = [(f"t{i}", None) for i in range(6)]
    power = [(f"t{i}", 300.0) for i in range(6)]
    result = run_smoothed_threshold(flow, power)
    assert result["fired"] is False