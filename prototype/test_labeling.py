from labeling import DROPOUT, OFF, RUNNING, label_readings, threshold_input


def test_positive_flow_is_running():
    assert label_readings([("t1", 5.0)], [("t1", 100.0)]) == [("t1", RUNNING, 5.0)]


def test_zero_flow_zero_power_is_off():
    assert label_readings([("t1", 0.0)], [("t1", 0.0)])[0][1] == OFF


def test_missing_flow_missing_power_is_off():
    assert label_readings([("t1", None)], [("t1", None)])[0][1] == OFF


def test_zero_flow_with_power_running_is_dropout():
    assert label_readings([("t1", 0.0)], [("t1", 300.0)])[0][1] == DROPOUT


def test_missing_flow_with_power_running_is_dropout():
    assert label_readings([("t1", None)], [("t1", 300.0)])[0][1] == DROPOUT


def test_timestamp_without_power_row_counts_as_missing_power():
    assert label_readings([("t1", 0.0)], [])[0][1] == OFF


def test_threshold_input_blanks_everything_but_running():
    labeled = [("t1", RUNNING, 5.0), ("t2", OFF, 0.0), ("t3", DROPOUT, 0.0)]
    assert threshold_input(labeled) == [("t1", 5.0), ("t2", None), ("t3", None)]