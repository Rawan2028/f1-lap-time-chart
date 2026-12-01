import requests
import pandas as pd

# 1. Find the 2024 British GP race
s = requests.get("https://api.openf1.org/v1/sessions",
    params={"year": 2024, "country_name": "United Kingdom", "session_name": "Race"}).json()
key = s[0]["session_key"]

# 2. Get every lap of that race
laps = pd.DataFrame(requests.get("https://api.openf1.org/v1/laps",
    params={"session_key": key}).json())

print(laps[["driver_number", "lap_number", "lap_duration"]].head(20))
