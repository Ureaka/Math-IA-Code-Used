import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv("hamilton_turn1_braking_data.csv")

t = data["Time_seconds"]
v = data["Speed_ms"]

# cubic velocity model
def velocity_model(t):
    return -1.862*t**3 + 16.66*t**2 - 51.88*t + 78.79

# smooth time values
t_model = np.linspace(
    t.min(),
    t.max(),
    300
)

v_model = velocity_model(t_model)

# telemetry vs model
plt.figure(figsize=(10,5))

# telemetry
plt.scatter(
    t,
    v,
    label="Telemetry data",
    s=25
)

# cubic
plt.plot(
    t_model,
    v_model,
    label="Cubic velocity model",
    color="red"
)

plt.xlabel("Time since brake application (s)")
plt.ylabel("Velocity (m/s)")
plt.title(
    "Hamilton Monza 2025 Turn 1 Braking Velocity Model vs Telemetry"
)

plt.grid()
plt.legend()

plt.show()