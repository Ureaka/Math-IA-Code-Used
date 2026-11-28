import fastf1
import pandas as pd
import matplotlib.pyplot as plt

fastf1.Cache.enable_cache("f1_cache")

# get fastest quali lap lewis
session = fastf1.get_session(2025, "Italian Grand Prix", "Q")
session.load()
lap = session.laps.pick_drivers("HAM").pick_fastest()

print("Lap selected:")
print(lap)

# save telemetry
telemetry = lap.get_telemetry()
telemetry.to_csv("hamilton_monza_qualifying_telemetry.csv", index=False)

print("Telemetry saved!")

# plot full lap speed vs distance

plt.figure(figsize=(12,5))

plt.plot(
    telemetry["Distance"],
    telemetry["Speed"]
)

# marks selected region T1
plt.axvline(
    750,
    color="red",
    linestyle="--",
    linewidth=1,
    label="Turn 1 region start (750 m)"
)

plt.axvline(
    950,
    color="red",
    linestyle="--",
    linewidth=1,
    label="Turn 1 region end (950 m)"
)

plt.xlabel("Distance (m)")
plt.ylabel("Speed (km/h)")
plt.title("Hamilton - Monza 2025 Qualifying Speed vs Distance")

plt.legend()
plt.grid()
plt.show()

# isolate T1
turn1 = telemetry[
    (telemetry["Distance"] >= 750) &
    (telemetry["Distance"] <= 950)
].copy()

turn1["Brake"] = turn1["Brake"].astype(bool)

# identify actual braking interval
braking_data = turn1[turn1["Brake"] == True]

braking_start = braking_data["Time"].iloc[0]
braking_end = braking_data["Time"].iloc[-1]

# find og telemetry time data
original_brake_start = (
    braking_start - telemetry["Time"].iloc[0]
).total_seconds()

original_brake_end = (
    braking_end - telemetry["Time"].iloc[0]
).total_seconds()


print(
    "Brake application begins at original telemetry time:",
    round(original_brake_start, 3),
    "s"
)

print(
    "Brake application ends at original telemetry time:",
    round(original_brake_end, 3),
    "s"
)

# turn to only braking phase
turn1_braking = turn1[
    (turn1["Time"] >= braking_start) &
    (turn1["Time"] <= braking_end)
].copy()

# make braking begin at 0
turn1_braking["Time_seconds"] = (
    turn1_braking["Time"] - braking_start
).dt.total_seconds()

turn1_braking["Speed_ms"] = (
    turn1_braking["Speed"] / 3.6
)

print(
    "New braking interval:",
    round(turn1_braking["Time_seconds"].min(), 3),
    "to",
    round(turn1_braking["Time_seconds"].max(), 3),
    "seconds"
)

# plot velocity vs time
plt.figure(figsize=(10,5))

plt.scatter(
    turn1_braking["Time_seconds"],
    turn1_braking["Speed_ms"]
)

plt.xlabel("Time since brake application (s)")
plt.ylabel("Speed (m/s)")
plt.title(
    "Hamilton - Monza 2025 Turn 1 Braking Phase"
)

plt.grid()
plt.show()

# save
turn1_braking.to_csv(
    "hamilton_turn1_braking_data.csv",
    index=False
)

print("Braking data saved!")