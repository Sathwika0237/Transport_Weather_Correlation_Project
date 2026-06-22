# Hamburg Transport & Weather Analysis
### Data Management and Curation — Databricks Medallion Architecture Pipeline

A data engineering project built on **Databricks (Free Edition)** that combines Hamburg public transport delay data with historical weather data to analyse the impact of weather on train delays. The pipeline follows the **Medallion Architecture** (Bronze → Silver → Gold) and delivers an interactive **Lakeview dashboard**.

---

## Project Structure

```
project/
├── 01_Bronze_Ingestion.py       # Ingest raw data into Delta tables
├── 02_Silver_Cleaning.py        # Clean and validate data
├── 03_Gold_Aggregation.py       # Aggregate for business objectives
├── 04_Dashboard                 # Lakeview dashboard definition
└── /Volumes/workspace/default/project_data/
    ├── DBtrainrides.csv          # Hamburg train rides (736 MB)
    ├── produkt_klima_tag_*.csv   # DWD weather data (historical + recent)
```

---

## Data Sources

| Dataset | Source | Size | Description |
|---|---|---|---|
| Hamburg Train Rides | DB Open Data | 736.48 MB | Train ride events with line, path, delay info |
| DWD Weather (historical) | Deutscher Wetterdienst | 4.45 MB | Daily climate data 1936–2025 |
| DWD Weather (recent) | Deutscher Wetterdienst | 76.78 KB | Recent daily weather (Dec 2024–Jun 2026) |

---

## Setup

### 1. Upload Data to Databricks Volume

Upload the raw CSV files to `/Volumes/workspace/default/project_data/` via the Databricks Catalog UI.

![Databricks Catalog — project_data volume](images/01_catalog_data_upload.png)

The catalog shows all 6 Delta tables created by the pipeline alongside the `project_data` volume.

---

## Pipeline

The pipeline consists of three notebooks wired together as a **Databricks Job**.

### Bronze Layer — Raw Ingestion

Reads the raw CSVs into Delta tables with no transformations. Acts as the single source of truth.

**Train data:** 154,982 rows ingested into `bronze_train_rides`

![Bronze train data](images/02_bronze_train_data.png)

**Weather data:** 32,873 rows ingested into `bronze_weather`

![Bronze weather data](images/03_bronze_weather_data.png)

---

### Silver Layer — Cleaning & Validation

Removes duplicates, drops nulls, standardises data types, and filters out sentinel values (e.g. `-999` used for missing measurements).

**Silver train data** (154,972 rows after removing 10 duplicates):

![Silver train data cleaned](images/04_silver_train_cleaned.png)

**Silver weather data** (32,873 rows, wind speed -999 values filtered):

![Silver weather data cleaned](images/05_silver_weather_cleaned.png)

---

### Gold Layer — Aggregation

Produces two aggregated tables aligned with the business objectives.

**`gold_delay_by_line`** — Average arrival/departure delay and total rides per train line:

![Gold delay by line](images/06_gold_delay_by_line.png)

---

## Business Objectives

### Business Objective 1: Train Delay Analysis

Identifies the top 10 most delayed train lines in Hamburg and analyses the relationship between ride volume and delay.

![Business Objective 1 charts](images/07_business_obj1_charts.png)

- **RB31** has the highest average arrival delay (~2.94 min)
- High-volume lines (line 1, line 3) cluster at lower delays, suggesting busier lines are better managed

---

### Business Objective 2: Weather Impact on Train Delays

Correlates daily average temperature and precipitation with train delays during July 2024.

![Business Objective 2 charts](images/08_business_obj2_charts.png)

- Higher temperatures (20–23°C) correlate with slightly higher delays
- Precipitation shows no clear linear relationship with delay in this sample week

---

## Databricks Job Pipeline

The three notebooks are orchestrated as a **Databricks Jobs pipeline** with sequential task dependencies:

`Bronze_Ingestion` → `Silver_Cleaning` → `Gold_Aggregation`

![Pipeline tasks](images/09_pipeline_tasks.png)

All three tasks run on **Serverless** compute. Typical run times: Bronze ~30s, Silver ~17s, Gold ~14s.

---

## Lakeview Dashboard

The final dashboard — **Hamburg Transport & Weather Analysis** — is published in Databricks and visualises both business objectives side by side.

🔗 **[View Live Dashboard](https://dbc-0e6d775c-9935.cloud.databricks.com/dashboardsv3/01f16d6820ff1a4193df167190382747/published?o=7474644508509582)**

![Published Lakeview dashboard](images/10_published_dashboard.png)

---

## Incremental Data Update

The pipeline supports adding new data and re-running to refresh the dashboard. This demonstrates the pipeline's ability to handle incremental loads.

To simulate an incremental load, a set of randomly generated rows are appended to `bronze_train_rides`. Since Python's `random` functions generate new values on every execution (no fixed seed), the appended data — and therefore the dashboard metrics — will differ on each run. This simulates the behaviour of a real-world pipeline receiving new data periodically.

### Before Update

A SQL query on `gold_delay_by_line` for line RB31 shows the baseline values:

![Before update SQL query](images/11_before_update_sql.png)

### Adding New Rows

Randomly generated test rows are appended to `bronze_train_rides`, bringing the total from 154,982 → 155,345 rows:

![New rows added terminal output](images/12_new_rows_added.png)

### Dashboard After Update

After re-running the pipeline, the Lakeview dashboard reflects the updated data — RB31's delay metrics change based on the newly appended rows:

![Dashboard after adding new data](images/13_dashboard_after_update.png)

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Databricks (Free Edition) | Unified data platform |
| Apache Spark / PySpark | Distributed data processing |
| Delta Lake | ACID-compliant storage layer |
| Databricks Jobs | Pipeline orchestration |
| Lakeview Dashboards | Interactive visualisation |
| Python (pandas, matplotlib) | EDA and chart generation |
| DWD Open Data | Weather source |
| DB Open Data | Train rides source |

---

## Author

**Sathwika Reddy Mandha**  
SRH University Campus Hamburg  
Data Management and Curation — Course Project
