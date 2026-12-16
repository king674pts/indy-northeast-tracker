import json, os, time, requests

os.makedirs("data/trails", exist_ok=True)
OVERPASS_URL = "https://overpass-api.de"

with open("data/resorts.json") as f:
    resorts = json.load(f)

for r in resorts:
    out_file = f"data/trails/{r['id']}.geojson"
    if os.path.exists(out_file):
        continue
    print(f"Fetching trails for {r['name']}...")
    query = f"""
    [out:json][timeout:25];
    (
      way["piste:type"](around:4000,{r['lat']},{r['lon']});
      way["aerialway"](around:4000,{r['lat']},{r['lon']});
    );
    out geom;
    """
    try:
        resp = requests.post(OVERPASS_URL, data={"data": query}, timeout=30)
        resp.raise_for_status()
        features = []
        for el in resp.json().get("elements", []):
            if "geometry" not in el:
                continue
            coords = [[pt["lon"], pt["lat"]] for pt in el["geometry"]]
            tags = el.get("tags", {})
            features.append({
                "type": "Feature",
                "properties": {
                    "name": tags.get("name", "Unnamed"),
                    "difficulty": tags.get("piste:difficulty", "unknown"),
                    "piste_type": tags.get("piste:type"),
                    "aerialway": tags.get("aerialway")
                },
                "geometry": {"type": "LineString", "coordinates": coords}
            })
        with open(out_file, "w") as f:
            json.dump({"type": "FeatureCollection", "features": features}, f)
    except Exception as e:
        print(f"Skipped {r['name']}: {e}")
    time.sleep(2)
