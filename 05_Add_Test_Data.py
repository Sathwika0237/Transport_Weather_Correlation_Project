# Databricks notebook source
# ================================================
# Notebook 5: Add Test Data
# Purpose: Simulate new incoming data to test
# the automated pipeline
# ================================================

from pyspark.sql import functions as F
from pyspark.sql.types import IntegerType
import random

# Load existing bronze table
df = spark.table("bronze_train_rides")

# Get 5000 RB31 rows
df_new = df.filter(F.col("line") == "RB31").limit(5000)

# Add realistic varying delays
df_new = df_new \
    .withColumn("arrival_delay_m", 
        (F.rand() * 30 + 10).cast(IntegerType())) \
    .withColumn("departure_delay_m", 
        (F.rand() * 30 + 10).cast(IntegerType()))

# Append to bronze table
df_new.write.mode("append").saveAsTable("bronze_train_rides")

print("New test rows added!")
print("New total bronze rows:", spark.table("bronze_train_rides").count())