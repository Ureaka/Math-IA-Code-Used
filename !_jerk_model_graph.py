import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv("hamilton_turn1_braking_data.csv")

print("Start time:", data["Time_seconds"].min())
print("End time:", data["Time_seconds"].max())

# jerk func
def jerk(t):
    return -11.17*t + 33.32

# use same time interval as braking data
t = np.linspace(0, 3.75, 200)

# calc jerk values
j = jerk(t)

# plot jerk
plt.figure(figsize=(10,5))

plt.plot(
    t,
    j,
    label="Rate of Change of Acceleration model"
)


plt.xlabel("Time (s)")
plt.ylabel("Rate of Change of Acceleration (m/s³)")
plt.title("Hamilton Monza Turn 1 Braking Rate of Change of Acceleration Model")

plt.grid()
plt.legend()
plt.show()