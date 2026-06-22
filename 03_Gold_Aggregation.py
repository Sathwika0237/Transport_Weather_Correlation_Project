# Databricks notebook source
# ================================================
# Notebook 3: Gold Layer - Business Objectives
# Project: Hamburg Transport & Weather Analysis
# ================================================
from pyspark.sql import functions as F

df_trains = spark.table("silver_train_hamburg")

# Average delay per train line
df_delay_by_line = df_trains.groupBy("line", "category") \
    .agg(
        F.round(F.avg("arrival_delay_m"), 2).alias("avg_arrival_delay"),
        F.round(F.avg("departure_delay_m"), 2).alias("avg_departure_delay"),
        F.count("ID").alias("total_rides"),
        F.sum(F.when(F.col("arrival_delay_m") > 5, 1)
        .otherwise(0)).alias("rides_delayed_over_5min")
    ) \
    .orderBy(F.desc("avg_arrival_delay"))

# Save as Gold table
df_delay_by_line.write.mode("overwrite") \
    .saveAsTable("gold_delay_by_line")

print("Gold - delay by line saved!")
df_delay_by_line.display()

# COMMAND ----------

# Business Objective 2: Weather vs Delay Correlation
df_trains = spark.table("silver_train_hamburg")
df_weather = spark.table("silver_weather_hamburg")

# Daily average delays
df_daily_delays = df_trains.groupBy("ride_date") \
    .agg(
        F.round(F.avg("arrival_delay_m"), 2).alias("avg_arrival_delay"),
        F.round(F.avg("departure_delay_m"), 2).alias("avg_departure_delay"),
        F.count("ID").alias("total_rides")
    )

# Join with weather data
df_weather_delay = df_daily_delays.join(
    df_weather,
    df_daily_delays.ride_date == df_weather.weather_date,
    "inner"
)

# Select final columns
df_weather_delay = df_weather_delay.select(
    "ride_date",
    "avg_arrival_delay",
    "avg_departure_delay",
    "total_rides",
    "temp_avg",
    "precipitation",
    "wind_speed",
    "cloud_cover"
).orderBy("ride_date")

# Save as Gold table
df_weather_delay.write.mode("overwrite") \
    .saveAsTable("gold_weather_delay_correlation")

print("Gold - weather-delay correlation saved!")
print("Joined rows:", df_weather_delay.count())
df_weather_delay.display()
