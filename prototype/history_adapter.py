def observations_to_readings(observations, sensor):
    """Turn history() observations into (timestamp, value) pairs for one sensor.

    observations: the list under result["observations"] from the IoT history tool.
    sensor: the full sensor name, e.g. "Chiller 6 Condenser Water Flow".

    A missing field, a null, or a value that isn't a number becomes None,
    so the rule checker treats it as a gap instead of a reading.
    """
    rows = []
    for obs in observations:
        raw = obs.get(sensor)
        try:
            value = None if raw is None else float(raw)
        except (TypeError, ValueError):
            value = None
        rows.append((obs["timestamp"], value))
    return rows

def fetch_all_observations(history_fn, site_name, asset_id, sensors, start, end):
    """Fetch every page of history for one window and return one combined list."""
    observations = []
    cursor = None
    while True:
        result = history_fn(
            site_name=site_name,
            asset_id=asset_id,
            start=start,
            end=end,
            sensors=sensors,
            cursor=cursor,
        )
        if not hasattr(result, "observations"):
            raise RuntimeError(f"history failed: {getattr(result, 'error', result)}")
        observations.extend(result.observations)
        if not result.has_more:
            break
        cursor = result.next_cursor
    return observations