from history_adapter import observations_to_readings
from rules_check import Rule, evaluate

SENSOR = "Chiller 6 Condenser Water Flow"

OBSERVATIONS = [
    {"asset_id": "Chiller 6", "timestamp": "2020-06-01T00:00:00", SENSOR: 6047.8850449535175},
    {"asset_id": "Chiller 6", "timestamp": "2020-06-01T00:15:00", SENSOR: 8082.3336510349445},
    {"asset_id": "Chiller 6", "timestamp": "2020-06-01T00:30:00", SENSOR: 1864.6537050444165},
    {"asset_id": "Chiller 6", "timestamp": "2020-06-01T00:45:00", SENSOR: 3565.4035051798683},
    {"asset_id": "Chiller 6", "timestamp": "2020-06-01T01:00:00", SENSOR: 9170.114467885769},
    {"asset_id": "Chiller 6", "timestamp": "2020-06-01T01:15:00", SENSOR: 7148.5443109127855},
    {"asset_id": "Chiller 6", "timestamp": "2020-06-01T01:30:00", SENSOR: 6167.9688528010865},
    {"asset_id": "Chiller 6", "timestamp": "2020-06-01T01:45:00", SENSOR: 4170.079739699693},
]


def test_converts_real_observations_to_pairs():
    rows = observations_to_readings(OBSERVATIONS, SENSOR)
    assert len(rows) == 8
    assert rows[0] == ("2020-06-01T00:00:00", 6047.8850449535175)


def test_missing_field_becomes_none():
    obs = [{"asset_id": "Chiller 6", "timestamp": "2020-06-01T00:00:00"}]
    assert observations_to_readings(obs, SENSOR) == [("2020-06-01T00:00:00", None)]


def test_null_value_becomes_none():
    obs = [{"timestamp": "2020-06-01T00:00:00", SENSOR: None}]
    assert observations_to_readings(obs, SENSOR) == [("2020-06-01T00:00:00", None)]


def test_non_numeric_value_becomes_none():
    obs = [{"timestamp": "2020-06-01T00:00:00", SENSOR: "n/a"}]
    assert observations_to_readings(obs, SENSOR) == [("2020-06-01T00:00:00", None)]


def test_real_window_does_not_fire_on_one_low_reading():
    # Only one reading (1864.65) is below 2000, so a 2-in-a-row rule stays quiet.
    readings = observations_to_readings(OBSERVATIONS, SENSOR)
    rule = Rule("flow_low", SENSOR, "<", 2000.0, 2, "create_work_order")
    assert evaluate(rule, readings).fired is False


def test_real_window_fires_when_requirement_is_one_reading():
    # Same data, but a 1-reading rule does fire. The count is a real choice.
    readings = observations_to_readings(OBSERVATIONS, SENSOR)
    rule = Rule("flow_low_any", SENSOR, "<", 2000.0, 1, "create_work_order")
    decision = evaluate(rule, readings)
    assert decision.fired is True
    assert decision.evidence == [("2020-06-01T00:30:00", 1864.6537050444165)]

from types import SimpleNamespace
from history_adapter import fetch_all_observations


def _page(observations, has_more, next_cursor):
    return SimpleNamespace(
        observations=observations, has_more=has_more, next_cursor=next_cursor
    )


def test_fetch_combines_all_pages_in_order():
    pages = {
        None: _page([{"timestamp": "t1"}], True, "c1"),
        "c1": _page([{"timestamp": "t2"}], True, "c2"),
        "c2": _page([{"timestamp": "t3"}], False, None),
    }
    calls = []

    def fake_history(**kwargs):
        calls.append(kwargs["cursor"])
        return pages[kwargs["cursor"]]

    combined = fetch_all_observations(
        fake_history, "MAIN", "Chiller 6", ["x"], "2020-06-01", "2020-06-02"
    )

    assert [obs["timestamp"] for obs in combined] == ["t1", "t2", "t3"]
    assert calls == [None, "c1", "c2"]