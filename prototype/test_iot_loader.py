from iot_loader import readings_from_docs


def _doc(ts, flow=None):
    doc = {"asset_id": "Chiller 6", "timestamp": ts}
    if flow is not None:
        doc["Chiller 6 Condenser Water Flow"] = flow
    return doc


def test_reads_the_sensor_value_for_the_asset():
    docs = [_doc("2020-06-01T00:30:00", flow=1864.65)]
    rows = readings_from_docs(docs, "Chiller 6", "Condenser Water Flow")
    assert rows == [("2020-06-01T00:30:00", 1864.65)]


def test_missing_sensor_becomes_none():
    docs = [_doc("2020-06-01T00:30:00")]
    rows = readings_from_docs(docs, "Chiller 6", "Condenser Water Flow")
    assert rows == [("2020-06-01T00:30:00", None)]


def test_other_assets_are_ignored():
    other = {"asset_id": "Chiller 9", "timestamp": "2020-06-01T00:30:00",
             "Chiller 9 Condenser Water Flow": 1.0}
    rows = readings_from_docs([other], "Chiller 6", "Condenser Water Flow")
    assert rows == []


def test_readings_come_back_in_time_order():
    docs = [
        _doc("2020-06-01T01:00:00", flow=2.0),
        _doc("2020-06-01T00:30:00", flow=1.0),
    ]
    rows = readings_from_docs(docs, "Chiller 6", "Condenser Water Flow")
    assert [ts for ts, _ in rows] == ["2020-06-01T00:30:00", "2020-06-01T01:00:00"]