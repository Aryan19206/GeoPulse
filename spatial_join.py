
from sedona.spark import SedonaContext

# Start Sedona Spark session
spark = (
    SedonaContext.builder()
    .appName("GeoPulse-Spatial-Join")
    .master("local[*]")
    .config(
        "spark.jars.packages",
        "org.apache.sedona:sedona-spark-3.5_2.12:1.7.1,"
        "org.datasyslab:geotools-wrapper:1.7.1-28.5"
    )
    .getOrCreate()
)

sedona = SedonaContext.create(spark)

# Load cleaned GPS data
gps = sedona.read.option("header", "true").csv(
    "data/processed/cleaned_gps_data.csv"
)

# Convert GPS coordinates into spatial points
gps.createOrReplaceTempView("gps")

gps_points = sedona.sql("""
    SELECT
        DeviceID,
        CAST(Lat AS DOUBLE) AS Lat,
        CAST(Long AS DOUBLE) AS Long,
        Timestamp,
        ST_SetSRID(
            ST_Point(
                CAST(Long AS DOUBLE),
                CAST(Lat AS DOUBLE)
            ),
            4326
        ) AS gps_point
    FROM gps
""")

gps_points.createOrReplaceTempView("gps_points")

# Load store locations and generate 500-metre catchments
stores = sedona.read.option("header", "true").csv(
    "data/stores/store_locations.csv"
)

stores.createOrReplaceTempView("stores")

catchments = sedona.sql("""
    SELECT
        StoreID,
        StoreName,
        ST_Buffer(
            ST_SetSRID(
                ST_Point(
                    CAST(Long AS DOUBLE),
                    CAST(Lat AS DOUBLE)
                ),
                4326
            ),
            500,
            true
        ) AS catchment_area
    FROM stores
""")

catchments.createOrReplaceTempView("catchments")

# Spatial join: identify GPS pings inside store catchments
visitor_data = sedona.sql("""
    SELECT
        c.StoreID,
        c.StoreName,
        g.DeviceID,
        g.Timestamp
    FROM gps_points g
    INNER JOIN catchments c
        ON ST_Contains(c.catchment_area, g.gps_point)
""")

visitor_data.createOrReplaceTempView("visitor_data")

# Calculate unique visitors for each store
visitor_counts = sedona.sql("""
    SELECT
        StoreID,
        StoreName,
        COUNT(DISTINCT DeviceID) AS unique_visitors,
        COUNT(*) AS total_gps_pings
    FROM visitor_data
    GROUP BY StoreID, StoreName
    ORDER BY StoreID
""")

print("\nStore Catchment Visitor Analysis:")
visitor_counts.show(truncate=False)

# Save spatial join results
visitor_data.write.mode("overwrite").option(
    "header", "true"
).csv("data/processed/store_visitor_data")

# Save visitor summary
visitor_counts.coalesce(1).write.mode("overwrite").option(
    "header", "true"
).csv("data/processed/store_visitor_summary")

print("\nSpatial join completed successfully!")

sedona.stop()


