import fastf1
import pandas as pd
import os

fastf1.Cache.enable_cache("f1_cache")

session = fastf1.get_session(2025, "Italian Grand Prix", "Q")
session.load()

lap = session.laps.pick_driver("HAM").pick_fastest()

print(lap)

telemetry = lap.get_telemetry()
telemetry.to_csv("hamilton_monza_qualifying_telemetry.csv")

print("Saved telemetry!")
print(telemetry.head())