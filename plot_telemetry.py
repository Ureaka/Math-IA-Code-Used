import pandas as pd
import matplotlib.pyplot as plt

# Load telemetry
data = pd.read_csv("hamilton_monza_qualifying_telemetry.csv")

# Plot speed vs distance
plt.figure(figsize=(10,5))

plt.plot(data["Time"], data["Speed"])

plt.xlabel("Time (s)")
plt.ylabel("Speed (km/h)")
plt.title("Hamilton - Monza 2025 Qualifying Speed Trace")

plt.grid()
plt.show()