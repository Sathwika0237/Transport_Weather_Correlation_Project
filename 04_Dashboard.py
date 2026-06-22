# Databricks notebook source
# ================================================
# Notebook 4: Dashboard - Visualizations
# Project: Hamburg Transport & Weather Analysis
# Data Sources: DBtrainrides (Kaggle), DWD Hamburg
# ================================================

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Load Gold tables
df_delay = spark.table("gold_delay_by_line").toPandas()
df_weather = spark.table("gold_weather_delay_correlation").toPandas()

print("Gold tables loaded successfully!")
print("Delay by line rows:", len(df_delay))
print("Weather correlation rows:", len(df_weather))

# COMMAND ----------

# ================================================
# Business Objective 1: Delay Analysis by Train Line
# ================================================

# Filter top 10 most delayed lines (with at least 100 rides)
df_top10 = df_delay[df_delay["total_rides"] >= 100] \
    .nlargest(10, "avg_arrival_delay")

fig, axes = plt.subplots(1, 2, figsize=(16, 6))
fig.suptitle("Business Objective 1: Hamburg Train Delay Analysis", 
             fontsize=16, fontweight="bold")

# Chart 1: Average arrival delay by line
axes[0].barh(df_top10["line"].astype(str), 
             df_top10["avg_arrival_delay"], 
             color="steelblue")
axes[0].set_xlabel("Average Arrival Delay (minutes)")
axes[0].set_ylabel("Train Line")
axes[0].set_title("Top 10 Most Delayed Train Lines")
axes[0].axvline(x=df_delay["avg_arrival_delay"].mean(), 
                color="red", linestyle="--", label="Average")
axes[0].legend()

# Chart 2: Total rides vs delays
axes[1].scatter(df_top10["total_rides"], 
                df_top10["avg_arrival_delay"],
                color="steelblue", s=100)
for i, row in df_top10.iterrows():
    axes[1].annotate(str(row["line"]), 
                    (row["total_rides"], row["avg_arrival_delay"]))
axes[1].set_xlabel("Total Rides")
axes[1].set_ylabel("Average Arrival Delay (minutes)")
axes[1].set_title("Rides Volume vs Delay")

plt.tight_layout()
plt.savefig("/tmp/objective1_delays.png", dpi=150, bbox_inches="tight")
plt.show()
print("Business Objective 1 chart saved!")

# COMMAND ----------

# ================================================
# Business Objective 2: Weather vs Delay Correlation
# ================================================

fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle("Business Objective 2: Weather Impact on Train Delays in Hamburg",
             fontsize=16, fontweight="bold")

# Chart 1: Daily delays over the week
axes[0].plot(df_weather["ride_date"], 
             df_weather["avg_arrival_delay"],
             marker="o", color="steelblue", label="Arrival Delay")
axes[0].plot(df_weather["ride_date"],
             df_weather["avg_departure_delay"],
             marker="o", color="orange", label="Departure Delay")
axes[0].set_xlabel("Date")
axes[0].set_ylabel("Average Delay (minutes)")
axes[0].set_title("Daily Train Delays (July 2024)")
axes[0].legend()
axes[0].tick_params(axis="x", rotation=45)

# Chart 2: Temperature vs Delay
axes[1].scatter(df_weather["temp_avg"],
                df_weather["avg_arrival_delay"],
                color="steelblue", s=150)
for i, row in df_weather.iterrows():
    axes[1].annotate(str(row["ride_date"])[-5:],
                    (row["temp_avg"], row["avg_arrival_delay"]))
axes[1].set_xlabel("Average Temperature (°C)")
axes[1].set_ylabel("Average Arrival Delay (minutes)")
axes[1].set_title("Temperature vs Delay")

# Chart 3: Precipitation vs Delay
axes[2].scatter(df_weather["precipitation"],
                df_weather["avg_arrival_delay"],
                color="orange", s=150)
for i, row in df_weather.iterrows():
    axes[2].annotate(str(row["ride_date"])[-5:],
                    (row["precipitation"], row["avg_arrival_delay"]))
axes[2].set_xlabel("Precipitation (mm)")
axes[2].set_ylabel("Average Arrival Delay (minutes)")
axes[2].set_title("Precipitation vs Delay")

plt.tight_layout()
plt.savefig("/tmp/objective2_weather.png", dpi=150, bbox_inches="tight")
plt.show()
print("Business Objective 2 chart saved!")