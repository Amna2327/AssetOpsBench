OFF = "off"
DROPOUT = "dropout"
RUNNING = "running"

def smoothed_running_runs(labeled, window=4):
    """Split labeled readings into running runs, then average each run over `window` readings.

    window=4 at 15-minute spacing is a one-hour average. Averages never cross an
    off or dropout reading, so a shutdown is never averaged into a run.
    Returns a list of runs, each a list of (timestamp, smoothed_value).
    """
    runs, current = [], []
    for ts, label, flow in labeled:
        if label in (RUNNING, DROPOUT):
            current.append((ts, flow))
        else:
            if current:
                runs.append(current)
            current = []
            current = []
    if current:
        runs.append(current)

    smoothed = []
    for run in runs:
        series = []
        for i in range(window - 1, len(run)):
            values = [v for _, v in run[i - window + 1 : i + 1] if v is not None]
            if len(values) < window:
                    continue
            series.append((run[i][0], sum(values) / window))
        if series:
                smoothed.append(series)
    return smoothed


def fires_on_sustained_low(smoothed_runs, limit, count):
    """Return the first streak of `count` consecutive smoothed values below limit, or None."""
    for series in smoothed_runs:
        length, start = 0, None
        for ts, value in series:
            if value < limit:
                if length == 0:
                    start = ts
                length += 1
                if length >= count:
                    return (start, length)
            else:
                length = 0
    return None

def label_readings(flow_rows, power_rows):
    """Label each flow reading as off, dropout, or running.

    flow_rows, power_rows: lists of (timestamp, value), where None means missing.
    Power is matched to flow by timestamp. A flow timestamp with no power row
    counts as missing power.
    """
    power_at = dict(power_rows)
    labeled = []
    for ts, flow in flow_rows:
        power = power_at.get(ts)
        if flow is not None and flow > 0:
            label = RUNNING
        elif power is None or power == 0:
            label = OFF
        else:
            label = DROPOUT
        labeled.append((ts, label, flow))
    return labeled


def threshold_input(labeled):
    """Blank only OFF readings. RUNNING and DROPOUT values both reach the threshold."""
    return [(ts, None if label == OFF else flow) for ts, label, flow in labeled]