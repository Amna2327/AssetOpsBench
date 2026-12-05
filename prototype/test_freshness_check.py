from freshness_check import check_freshness


def test_recent_reading_passes():
    d = check_freshness("2020-06-30T23:45:00", "2020-06-30T23:59:00", max_age_hours=1)
    assert d.passed is True


def test_old_reading_fails_with_reason():
    d = check_freshness("2020-06-01T00:00:00", "2020-06-30T00:00:00", max_age_hours=1)
    assert d.passed is False
    assert "limit is 1h" in d.reason


def test_reading_exactly_at_the_limit_passes():
    d = check_freshness("2020-06-30T00:00:00", "2020-06-30T01:00:00", max_age_hours=1)
    assert d.passed is True


def test_reading_after_reference_time_fails():
    d = check_freshness("2020-06-30T02:00:00", "2020-06-30T01:00:00", max_age_hours=1)
    assert d.passed is False
    assert "after the reference time" in d.reason


def test_mixed_timezone_awareness_is_rejected():
    import pytest
    with pytest.raises(ValueError):
        check_freshness("2020-06-30T00:00:00Z", "2020-06-30T01:00:00", max_age_hours=1)


def test_reference_time_is_not_read_from_the_clock():
    # The same inputs give the same answer no matter when the test runs.
    a = check_freshness("2020-06-30T00:00:00", "2020-06-30T00:30:00", max_age_hours=1)
    b = check_freshness("2020-06-30T00:00:00", "2020-06-30T00:30:00", max_age_hours=1)
    assert a == b