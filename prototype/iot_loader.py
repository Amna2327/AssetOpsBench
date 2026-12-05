import os

import requests

COUCH_URL = os.environ.get("COUCHDB_URL", "http://localhost:5984")
AUTH = (
    os.environ.get("COUCHDB_USERNAME", "admin"),
    os.environ.get("COUCHDB_PASSWORD", "password"),
)


def readings_from_docs(docs, asset_id, sensor):
    """Turn IoT documents into sorted (timestamp, value) pairs for one sensor.

    The sensor field is stored as "<asset> <sensor>". A missing field
    becomes None, so the rule checker treats it as a gap.
    """
    field = f"{asset_id} {sensor}"
    rows = []
    for doc in docs:
        if doc.get("asset_id") != asset_id:
            continue
        value = doc.get(field)
        rows.append((doc["timestamp"], None if value is None else float(value)))
    rows.sort(key=lambda row: row[0])
    return rows


def fetch_iot_docs(asset_id):
    """Fetch every IoT document for one asset from CouchDB."""
    response = requests.post(
        f"{COUCH_URL}/iot/_find",
        json={
            "selector": {"dataset": "iot", "asset_id": asset_id},
            "limit": 100000,
        },
        auth=AUTH,
        timeout=60,
    )
    response.raise_for_status()
    return response.json()["docs"]