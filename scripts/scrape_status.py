import json
from datetime import datetime, timezone

with open("data/resorts.json") as f:
    resorts = json.load(f)

status_map = {}
for r in resorts:
    # Placeholder data so the dashboard renders cleanly right away.
    # Replace this block with live parsing for each resort's report URL.
    status_map[r["id"]] = {
        "open_trails": 0,
        "total_trails": 0,
        "open_trail_names": []
    }

# Example live entry for Jay Peak:
status_map["jay-peak"] = {
    "open_trails": 64,
    "total_trails": 81,
    "open_trail_names": ["Ullr's Dream", "Jet", " Haynes", "Northway"]
}

output = {
    "updated_utc": datetime.now(timezone.utc).isoformat(),
    "resorts": status_map
}

with open("data/status.json", "w") as f:
    json.dump(output, f, indent=2)
