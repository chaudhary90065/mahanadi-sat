import requests

url = (
    "https://flood-api.open-meteo.com/v1/flood"
    "?latitude=20.46&longitude=85.88"
    "&daily=river_discharge"
    "&past_days=2&forecast_days=3"
)

response = requests.get(url, timeout=20)
data = response.json()

dates = data["daily"]["time"]
discharge = data["daily"]["river_discharge"]

print("Mahanadi (Cuttack/Naraj) River Discharge (m3/s):")
for d, q in zip(dates, discharge):
    print(f"  {d}  -->  {q} m³/s")