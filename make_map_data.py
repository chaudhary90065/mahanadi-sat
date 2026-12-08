import json
import requests
import numpy as np
import pystac_client
import planetary_computer
import rasterio

# 1. River Discharge fetch karo
river_url = (
    "https://flood-api.open-meteo.com/v1/flood"
    "?latitude=20.46&longitude=85.88"
    "&daily=river_discharge"
    "&past_days=2&forecast_days=3"
)
river_data = requests.get(river_url, timeout=20).json()["daily"]

# 2. Latest Sentinel-2 NDWI share nikalao
catalog = pystac_client.Client.open(
    "https://planetarycomputer.microsoft.com/api/stac/v1",
    modifier=planetary_computer.sign_inplace,
)
bbox = [85.65, 19.95, 86.75, 20.75]
items = list(
    catalog.search(
        collections=["sentinel-2-l2a"],
        bbox=bbox,
        query={"eo:cloud_cover": {"lt": 30}},
        max_items=1,
        sortby=[{"field": "datetime", "direction": "desc"}],
    ).items()
)

item = items[0]
with rasterio.open(item.assets["B03"].href) as src_g, rasterio.open(item.assets["B08"].href) as src_n:
    out_shape = (1, src_g.height // 16, src_g.width // 16)
    green = src_g.read(1, out_shape=out_shape).astype("float32")
    nir = src_n.read(1, out_shape=out_shape).astype("float32")

denom = green + nir
with np.errstate(divide="ignore", invalid="ignore"):
    ndwi = np.where((denom > 0) & np.isfinite(denom), (green - nir) / denom, 0.0)

water_pct = round(float(np.sum(ndwi > 0.15) / ndwi.size * 100), 2)
latest_discharge = river_data["river_discharge"][-1]

# Risk status decide karo (simple threshold example)
if latest_discharge > 15000 or water_pct > 5.0:
    alert_level = "HIGH FLOOD ALERT"
    advice = "Low-lying areas near riverbanks may face flooding. Move to higher ground / shelter."
elif latest_discharge > 5000 or water_pct > 1.5:
    alert_level = "WATCH"
    advice = "River flow or surface water is elevated. Stay alert and monitor updates."
else:
    alert_level = "NORMAL / SAFE"
    advice = "River discharge and detected water extent are in normal range."

summary = {
    "scene_id": item.id,
    "scene_date": str(item.datetime),
    "cloud_cover_pct": round(float(item.properties.get("eo:cloud_cover", 0.0)), 4),
    "water_share_pct": water_pct,
    "latest_discharge_m3s": latest_discharge,
    "dates": river_data["time"],
    "discharges": river_data["river_discharge"],
    "alert_level": alert_level,
    "advice": advice,
}

with open("status.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)

print("status.json ready:", alert_level, "| Water %:", water_pct, "| Discharge:", latest_discharge)