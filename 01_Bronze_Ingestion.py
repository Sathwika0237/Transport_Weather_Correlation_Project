# Databricks notebook source
# ================================================
# Notebook 1: Bronze Layer - Raw Data Ingestion
# Project: Hamburg Transport & Weather Analysis
# ================================================
from pyspark.sql import functions as F

# Load and filter Hamburg train data
df_trains = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .load("/Volumes/workspace/default/project_data/DBtrainrides.csv") \
    .filter(F.col("city") == "Hamburg")

# Save as Bronze table
df_trains.write.mode("overwrite").saveAsTable("bronze_train_rides")

print("Bronze train data loaded!")
print("Total Hamburg rows:", df_trains.count())
df_trains.display()

# COMMAND ----------

# Load DWD Weather Data
df_weather = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .option("sep", ";") \
    .load("/Volumes/workspace/default/project_data/produkt_klima_tag_19360101_20251231_01975.txt")

# Fix column names
new_columns = [c.strip().replace(" ", "_") for c in df_weather.columns]
df_weather = df_weather.toDF(*new_columns)

# Save as Bronze table
df_weather.write.mode("overwrite").saveAsTable("bronze_weather")

print("Bronze weather data loaded!")
print("Total weather rows:", df_weather.count())
df_weather.display()