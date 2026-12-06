from datetime import datetime, timedelta
from types import SimpleNamespace

from evaluator import run_flow_rule

RULE = SimpleNamespace(
    name="flow_low", asset="Chiller 6", below=2000, consecutive=3, window_readings=4,
    guards=[SimpleNamespace(hours=24), SimpleNamespace(seconds=900, tolerance=60)],
)
START = datetime(2020, 6, 30, 0, 0)


def rows(value, n=8, step=900):
    return [((START + timedelta(seconds=i * step)).isoformat(), value) for i in range(n)]


def test_fires_when_guards_pass():
    flow, power = rows(1000.0), rows(100.0)
    assert run_flow_rule(RULE, flow, power, flow[-1][0])["fired"] is True


def test_stale_data_is_blocked():
    flow, power = rows(1000.0), rows(100.0)
    ref = (START + timedelta(days=3)).isoformat()
    result = run_flow_rule(RULE, flow, power, ref)
    assert result["fired"] is False and result["blocked_by"] == "freshness"


def test_irregular_interval_is_blocked():
    flow, power = rows(1000.0, step=3600), rows(100.0, step=3600)
    result = run_flow_rule(RULE, flow, power, flow[-1][0])
    assert result["fired"] is False and result["blocked_by"] == "interval"


def test_fired_result_carries_failure_modes():
    flow, power = rows(1000.0), rows(100.0)
    registry = {"Chiller 6": ["seal leakage"]}
    result = run_flow_rule(RULE, flow, power, flow[-1][0], registry)
    assert result["failure_modes"] == ["seal leakage"]