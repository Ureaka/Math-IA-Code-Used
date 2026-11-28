import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("hamilton_monza_qualifying_telemetry.csv")

plt.figure(figsize=(12,5))

plt.plot(data["Distance"], data["Speed"])

plt.xlabel("Distance (m)")
plt.ylabel("Speed (km/h)")
plt.title("Hamilton Monza 2025 Qualifying - Speed Trace")

plt.grid()
plt.show()