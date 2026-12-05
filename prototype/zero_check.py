from iot_loader import fetch_iot_docs, readings_from_docs

ASSET = "Chiller 6"
FLOW = "Condenser Water Flow"
POWER = "Power Input"
RUN = "Run Status"
MIN_LONG_STRETCH = 4

docs = fetch_iot_docs(ASSET)
flow = readings_from_docs(docs, ASSET, FLOW)
power = readings_from_docs(docs, ASSET, POWER)
run = readings_from_docs(docs, ASSET, RUN)


def zero_stretches(rows):
    """Return lengths of consecutive zero runs, with the start timestamp of each."""
    stretches = []
    start, length = None, 0
    for ts, value in rows:
        if value == 0:
            if length == 0:
                start = ts
            length += 1
        else:
            if length:
                stretches.append((start, length))
            length = 0
    if length:
        stretches.append((start, length))
    return stretches


def summarize(name, rows):
    zeros = [ts for ts, v in rows if v == 0]
    missing = [ts for ts, v in rows if v is None]
    stretches = zero_stretches(rows)
    long = [s for s in stretches if s[1] > MIN_LONG_STRETCH]
    print(f"\n== {name} ==")
    print(f"zeros: {len(zeros)}  missing: {len(missing)}  total: {len(rows)}")
    if zeros:
        print(f"first zero: {zeros[0]}  last zero: {zeros[-1]}")
    print(f"zero stretches: {len(stretches)}  longer than {MIN_LONG_STRETCH}: {len(long)}")
    for start, length in long[:5]:
        print(f"  long stretch starting {start}, {length} readings")


summarize(FLOW, flow)
summarize(POWER, power)
summarize(RUN, run)

flow_zero_ts = {ts for ts, v in flow if v == 0}
power_zero_ts = {ts for ts, v in power if v == 0}
overlap = flow_zero_ts & power_zero_ts
print(f"\nflow zeros also zero in power: {len(overlap)} of {len(flow_zero_ts)}")

run_on = [ts for ts, v in run if v is not None and v != 0]
run_off = [ts for ts, v in run if v == 0]
print(f"run status non-zero: {len(run_on)}  zero: {len(run_off)}")
print(f"flow zeros that have a run-status record: {len(flow_zero_ts & set(ts for ts, _ in run))}")