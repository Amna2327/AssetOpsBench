from interval_check import check_interval


def _quarter_hours(n, start_hour=0):
    """n timestamps spaced 15 minutes apart, as ISO strings."""
    base = 2020 * 0  # placeholder to keep the helper readable
    from datetime import datetime, timedelta
    t0 = datetime(2020, 6, 1, start_hour, 0, 0)
    return [(t0 + timedelta(minutes=15 * i)).isoformat() for i in range(n)]


def test_regular_15_minute_stream_passes():
    decision = check_interval(_quarter_hours(8), expected_seconds=900, tolerance_seconds=60)
    assert decision.passed is True
    assert decision.median_gap_seconds == 900


def test_hourly_stream_fails_against_15_minute_expectation():
    times = [f"2020-06-01T{h:02d}:00:00" for h in range(6)]
    decision = check_interval(times, expected_seconds=900, tolerance_seconds=60)
    assert decision.passed is False
    assert decision.median_gap_seconds == 3600


def test_one_long_outage_does_not_fail_a_regular_stream():
    times = _quarter_hours(20)
    times.append("2020-06-02T12:00:00")  # one gap of many hours
    decision = check_interval(times, expected_seconds=900, tolerance_seconds=60)
    assert decision.passed is True


def test_unsorted_timestamps_are_measured_in_time_order():
    times = list(reversed(_quarter_hours(8)))
    decision = check_interval(times, expected_seconds=900, tolerance_seconds=60)
    assert decision.passed is True


def test_too_few_readings_fail_with_a_reason():
    decision = check_interval(["2020-06-01T00:00:00"], 900, 60)
    assert decision.passed is False
    assert "not enough readings" in decision.reason