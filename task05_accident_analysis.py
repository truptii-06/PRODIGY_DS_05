import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Ensure output directory exists
os.makedirs("output", exist_ok=True)

# Load dataset
df = pd.read_csv("data/us_accidents_sample.csv")

# Convert Start_Time to datetime
df["Start_Time"] = pd.to_datetime(df["Start_Time"], errors="coerce")

# Extract hour
df["Hour"] = df["Start_Time"].dt.hour

# Drop missing values
df = df.dropna(subset=["Hour", "Weather_Condition", "State"])

# 1️⃣ Accidents by Time of Day
plt.figure()
sns.countplot(x="Hour", data=df)
plt.title("Accidents by Time of Day")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")
plt.savefig("output/accidents_by_hour.png")
plt.show()

# 2️⃣ Accidents by Weather Condition (Top 10)
top_weather = df["Weather_Condition"].value_counts().head(10).index
weather_df = df[df["Weather_Condition"].isin(top_weather)]

plt.figure(figsize=(10, 6))
sns.countplot(y="Weather_Condition", data=weather_df)
plt.title("Accidents by Weather Condition")
plt.xlabel("Count")
plt.ylabel("Weather Condition")
plt.savefig("output/accidents_by_weather.png")
plt.show()

# 3️⃣ Accident Hotspots by State (Top 10)
top_states = df["State"].value_counts().head(10)

plt.figure(figsize=(8, 5))
top_states.plot(kind="bar")
plt.title("Top 10 Accident Hotspot States")
plt.xlabel("State")
plt.ylabel("Number of Accidents")
plt.savefig("output/accidents_by_state.png")
plt.show()

