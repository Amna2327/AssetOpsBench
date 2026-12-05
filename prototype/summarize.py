from iot_loader import fetch_iot_docs, readings_from_docs
import statistics

ASSET = "Chiller 6"

docs = fetch_iot_docs(ASSET)
prefix = f"{ASSET} "
sensors = sorted({
    key[len(prefix):]
    for doc in docs
    for key in doc
    if key.startswith(prefix)
})

print(f"{len(docs)} documents for {ASSET}")
for sensor in sensors:
    values = [v for _, v in readings_from_docs(docs, ASSET, sensor) if v is not None]
    if not values:
        print(f"{sensor}: no values")
        continue
    print(f"{sensor}: n={len(values)} min={min(values):.2f} "
          f"median={statistics.median(values):.2f} max={max(values):.2f}")