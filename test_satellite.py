import numpy as np
import pystac_client
import planetary_computer
import rasterio

catalog = pystac_client.Client.open(
    "https://planetarycomputer.microsoft.com/api/stac/v1",
    modifier=planetary_computer.sign_inplace,
)

bbox = [85.65, 19.95, 86.75, 20.75]
search = catalog.search(
    collections=["sentinel-2-l2a"],
    bbox=bbox,
    query={"eo:cloud_cover": {"lt": 30}},
    max_items=1,
    sortby=[{"field": "datetime", "direction": "desc"}],
)

items = list(search.items())
if not items:
    print("Koi image nahi mili. Cloud limit badha kar dekho (jaise 60).")
    exit()

item = items[0]
print("Scene ID:", item.id)
print("Date & Time:", item.datetime)
print("Cloud Cover %:", item.properties.get("eo:cloud_cover"))

green_url = item.assets["B03"].href
nir_url = item.assets["B08"].href

with rasterio.open(green_url) as src_g, rasterio.open(nir_url) as src_n:
    out_shape = (1, src_g.height // 16, src_g.width // 16)
    green = src_g.read(1, out_shape=out_shape).astype("float32")
    nir = src_n.read(1, out_shape=out_shape).astype("float32")

denom = green + nir
ndwi = np.where(denom == 0, 0, (green - nir) / denom)

water_pixels = np.sum(ndwi > 0.15)
total_pixels = ndwi.size
print(f"Water pixels (NDWI > 0.15): {water_pixels} / {total_pixels}")
print(f"Approximate water share in frame: {(water_pixels / total_pixels) * 100:.2f}%")