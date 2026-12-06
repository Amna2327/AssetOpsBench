from servers.rules import main


def test_tool_takes_no_reference_argument():
    import inspect
    params = inspect.signature(main.evaluate_flow_rule).parameters
    assert "reference_time" not in params


def test_stale_data_stops_before_threshold(monkeypatch):
    monkeypatch.setattr(main, "DEFAULT_REFERENCE", "2026-12-06T00:00:00")
    result = main.evaluate_flow_rule()
    assert result["fired"] is False
    assert result["stopped"] == "freshness"


def test_current_sample_run_fires():
    result = main.evaluate_flow_rule()
    assert result["fired"] is True