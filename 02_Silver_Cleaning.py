# Databricks notebook source
# ================================================
# Notebook 2: Silver Layer - Data Cleaning
# Project: Hamburg Transport & Weather Analysis
# ================================================

from pyspark.sql import functions as F

# Clean Train data
df_trains = spark.table("bronze_train_rides")

# 1. Remove rows where critical columns are null
df_trains_clean = df_trains.dropna(
    subset=["arrival_delay_m", "departure_delay_m", "line", "station"])

# 2. Fill non-critical nulls with default values
df_trains_clean = df_trains_clean.fillna({
    "path": "Unknown",
    "info": "No info"
})

# 3. Remove duplicates
df_trains_clean = df_trains_clean.dropDuplicates()

# 4. Round delay columns
df_trains_clean = df_trains_clean \
    .withColumn("arrival_delay_m", 
        F.round(F.col("arrival_delay_m"), 2)) \
    .withColumn("departure_delay_m", 
        F.round(F.col("departure_delay_m"), 2))

# 5. Extract date
df_trains_clean = df_trains_clean.withColumn(
    "ride_date",
    F.to_date(F.col("arrival_plan"))
)

print("Train data cleaned!")
print("Before cleaning:", df_trains.count(), "rows")
print("After cleaning:", df_trains_clean.count(), "rows")
df_trains_clean.display()

# COMMAND ----------

# Clean Weather Data
df_weather = spark.table("bronze_weather")

# Fix date column
df_weather_clean = df_weather.withColumn(
    "weather_date",
    F.to_date(F.col("MESS_DATUM").cast("string"), "yyyyMMdd")
)

# Select and round relevant columns
df_weather_clean = df_weather_clean.select(
    "weather_date",
    F.round(F.col("TMK"), 2).alias("temp_avg"),
    F.round(F.col("RSK"), 2).alias("precipitation"),
    F.round(F.col("FM"), 2).alias("wind_speed"),
    F.round(F.col("NM"), 2).alias("cloud_cover")
)

# Remove nulls and duplicates
df_weather_clean = df_weather_clean.dropna().dropDuplicates()

print("Weather data cleaned!")
print("Weather rows:", df_weather_clean.count())
df_weather_clean.display()

# COMMAND ----------

# Save Silver tables
df_trains_clean.write.mode("overwrite") \
    .saveAsTable("silver_train_hamburg")
df_weather_clean.write.mode("overwrite") \
    .saveAsTable("silver_weather_hamburg")

print("Silver tables saved!")
print("Silver train rows:", df_trains_clean.count())
print("Silver weather rows:", df_weather_clean.count())