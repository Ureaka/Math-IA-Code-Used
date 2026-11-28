import pandas as pd

data = pd.read_csv("hamilton_turn1_braking_data.csv")

print(data.columns)

print(data[["Time_seconds", "Brake", "Speed_ms"]].head(20))

print(data[data["Brake"] == True]["Time_seconds"].min())
print(data[data["Brake"] == True]["Time_seconds"].max())