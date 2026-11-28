import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


data = pd.read_csv("hamilton_turn1_braking_data.csv")

t = data["Time_seconds"]
v = data["Speed_ms"]


# linear vs quadratic vs cubic
models = {}
r2_values = {}

for degree in [1, 2, 3]:

    # polynomial regression
    coefficients = np.polyfit(t, v, degree)

    # create polynomial function
    model = np.poly1d(coefficients)

    # predicted values
    predicted = model(t)

    # calc R^2
    ss_res = np.sum((v - predicted)**2)
    ss_tot = np.sum((v - np.mean(v))**2)

    r2 = 1 - (ss_res / ss_tot)

    # store model and R^2
    models[degree] = model
    r2_values[degree] = r2

    print("--------------------------------")
    print(f"Degree {degree} Polynomial")
    print("Equation:")
    print(model)
    print("R² =", r2)


# -------------------------------
# Plot models
# -------------------------------

plt.figure(figsize=(10,5))

# Actual telemetry data
plt.scatter(
    t,
    v,
    label="Telemetry data"
)


# Smooth time values for curves
t_smooth = np.linspace(
    t.min(),
    t.max(),
    200
)


# Plot models with R² values
plt.plot(
    t_smooth,
    models[1](t_smooth),
    label=f"Linear (R²={r2_values[1]:.3f})"
)

plt.plot(
    t_smooth,
    models[2](t_smooth),
    label=f"Quadratic (R²={r2_values[2]:.3f})"
)

plt.plot(
    t_smooth,
    models[3](t_smooth),
    label=f"Cubic (R²={r2_values[3]:.3f})"
)


# Labels
plt.xlabel("Time (s)")
plt.ylabel("Speed (m/s)")
plt.title("Hamilton Monza Turn 1 Braking Velocity Models")

plt.grid()
plt.legend()
plt.show()