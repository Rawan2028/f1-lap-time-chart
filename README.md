# F1 Lap-Time Chart: 2024 British GP

Compares Hamilton, Verstappen and Norris lap by lap.

## How it works
- Gets race data from the free OpenF1 API
- Uses pandas to filter each driver's laps
- Plots lap times with matplotlib (lower = faster)

## Run it
pip3 install requests pandas matplotlib
python3 chart.py

## What I learned
F1 now locks its timing data behind an F1 TV login, so I switched from FastF1 to OpenF1.
