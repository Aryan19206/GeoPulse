# 📍 GeoPulse – Hyper-Local Retail Mobility Analytics

GeoPulse is a geospatial analytics project that uses anonymized GPS mobility data to analyze customer footfall, store catchment areas, and geographic overlap between retail stores.

## 🛠️ Tech Stack

- Python & Pandas
- Apache Spark & Apache Sedona
- Snowflake
- dbt
- Streamlit & Plotly

## 🚀 Key Features

- Generated 100,000 synthetic GPS pings.
- Cleaned and processed location data.
- Performed spatial joins using Apache Sedona.
- Analyzed 500-metre store catchment areas.
- Calculated unique visitors and hourly footfall.
- Analyzed geographic overlap between stores.
- Built an interactive Streamlit dashboard connected to Snowflake.

## 📊 Sample Results

| Store | Unique Visitors | GPS Pings |
|---|---:|---:|
| Store A | 2,850 | 4,917 |
| Store B | 2,488 | 3,806 |
| Store C | 2,190 | 3,176 |

## 🏗️ Workflow

GPS Data → Data Cleaning → Apache Spark & Sedona → Snowflake → dbt → Streamlit Dashboard

## ▶️ Run the Dashboard

```bash
git clone https://github.com/Aryan19206/GeoPulse.git
cd GeoPulse
python3.12 -m venv .venv312
source .venv312/bin/activate
pip install pyspark geopandas apache-sedona snowflake-connector-python dbt-core dbt-snowflake streamlit plotly pandas
streamlit run dashboard/app.py
```

Configure your Snowflake credentials locally in `dashboard/.streamlit/secrets.toml`. Never upload credentials to GitHub.

## 👨‍💻 Author

**Aryan Gupta**

