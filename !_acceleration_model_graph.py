import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv("hamilton_turn1_braking_data.csv")

print("Start time:", data["Time_seconds"].min())
print("End time:", data["Time_seconds"].max())

# acceleration func
def acceleration(t):
    return -5.586*t**2 + 33.32*t - 51.88


# same time interval as braking data
t = np.linspace(0, 3.75, 200)

# Calculate acceleration values
a = acceleration(t)


# plot acceleration
plt.figure(figsize=(10,5))

plt.plot(
    t,
    a,
    label="Acceleration model"
)


plt.xlabel("Time (s)")
plt.ylabel("Acceleration (m/s²)")
plt.title("Hamilton Monza Turn 1 Braking Acceleration Model")

plt.grid()
plt.legend()
plt.show()