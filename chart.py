import requests
import pandas as pd
import matplotlib.pyplot as plt

s = requests.get("https://api.openf1.org/v1/sessions",
    params={"year": 2024, "country_name": "United Kingdom", "session_name": "Race"}).json()
key = s[0]["session_key"]
laps = pd.DataFrame(requests.get("https://api.openf1.org/v1/laps",
    params={"session_key": key}).json())

drivers = {44: "Hamilton", 1: "Verstappen", 4: "Norris"}
for num, name in drivers.items():
    d = laps[laps["driver_number"] == num]
    plt.plot(d["lap_number"], d["lap_duration"], label=name)

plt.ylim(85, 110)  # hides pit-stop laps so the chart is readable
plt.xlabel("Lap")
plt.ylabel("Lap time (seconds)")
plt.title("2024 British GP: lap times")
plt.legend()
plt.savefig("lap_chart.png")
plt.show()
