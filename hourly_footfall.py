
from sedona.spark import SedonaContext
from pyspark.sql.functions import (
    col,
    to_timestamp,
    date_trunc,
    countDistinct,
    count
)

# Start Spark session
spark = (
    SedonaContext.builder()
    .appName("GeoPulse-Hourly-Footfall")
    .master("local[*]")
    .config(
        "spark.jars.packages",
        "org.apache.sedona:sedona-spark-3.5_2.12:1.7.1,"
        "org.datasyslab:geotools-wrapper:1.7.1-28.5"
    )
    .getOrCreate()
)

sedona = SedonaContext.create(spark)

# Load spatial join results
visitor_data = spark.read.option("header", "true").csv(
    "data/processed/store_visitor_data"
)

# Convert timestamp into Spark timestamp format
visitor_data = visitor_data.withColumn(
    "event_time",
    to_timestamp(col("Timestamp"))
)

# Calculate hourly footfall for each store
hourly_footfall = (
    visitor_data
    .filter(col("event_time").isNotNull())
    .withColumn("hour", date_trunc("hour", col("event_time")))
    .groupBy("StoreID", "StoreName", "hour")
    .agg(
        countDistinct("DeviceID").alias("unique_visitors"),
        count("*").alias("total_gps_pings")
    )
 
