\# MAHANADI-SAT: 3U CubeSat Mission \& Flood Monitor



3U CubeSat mission design (`MAHANADI-SAT`) for daily flood extent monitoring across the Mahanadi River Delta in Odisha, paired with a live Python data pipeline and interactive web monitor.



\## Mission Highlights

\- \*\*Bus \& Orbit:\*\* 3U CubeSat ($10 \\times 10 \\times 34\\text{ cm}$, $\\le 6\\text{ kg}$) in a $500\\text{ km}$ Sun-synchronous orbit ($7,616.6\\text{ m/s}$, $94.47\\text{ min}$ period, $35.69\\text{ min}$ max eclipse).

\- \*\*Power \& Battery:\*\* $20\\text{ W}$ solar array ($14\\text{ W}$ average in sunlight), $67.01\\text{ Wh/day}$ load (with 20% margin), and worst-case eclipse battery discharge $\\le 6.5\\%$ (within the $20\\%$ limit).

\- \*\*Data Budget:\*\* $12\\text{ images/day}$ ($10\\text{ MB}$ each = $120\\text{ MB/day}$) easily fits inside the $360\\text{ MB/day}$ S-band downlink capacity ($2\\text{ Mbit/s}$ across $24\\text{ min}$ usable daily pass time).



\## Live Prototype Included

\- `test\_river.py`: Fetches Mahanadi river discharge ($\\text{m}^3/\\text{s}$) via the Open-Meteo Flood API.

\- `test\_satellite.py`: Queries Sentinel-2 Level-2A COGs via Microsoft Planetary Computer and computes NDWI water share.

\- `make\_map\_data.py`: Generates `status.json` combining river discharge and NDWI water share.

\- `index.html`: Interactive Leaflet map showing the Mahanadi Delta box, relief shelters, click-to-measure distance to nearest shelter, and English/Odia toggle.



\## How to Run Locally

```bash

pip install pystac-client planetary-computer rasterio numpy requests

python make\_map\_data.py

python -m http.server 8080



