import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


data = pd.read_csv("hamilton_turn1_braking_data.csv")

t = data["Time_seconds"]
v = data["Speed_ms"]


# cubic model
coefficients = np.polyfit(t, v, 3)
model = np.poly1d(coefficients)

# predicted values
predicted = model(t)

# residuals
residuals = v - predicted

# rmse
rmse = np.sqrt(np.mean(residuals**2))

print("RMSE:", rmse, "m/s")


# print biggest and smallest residuals
print("Largest residual:", residuals.max(), "m/s")
print("Smallest residual:", residuals.min(), "m/s")

print("Largest absolute residual:", np.abs(residuals).max(), "m/s")
print("Smallest absolute residual:", np.abs(residuals).min(), "m/s")


# residual plot
plt.figure(figsize=(10,5))

plt.scatter(t, residuals)

# zero line
plt.axhline(y=0, color="black", linestyle="--")

plt.xlabel("Time (s)")
plt.ylabel("Residual (m/s)")
plt.title("Hamilton Monza Turn 1 Braking Residuals")

plt.grid()
plt.show()
