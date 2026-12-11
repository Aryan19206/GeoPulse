

from sedona.spark import SedonaContext

spark = (
    SedonaContext.builder()
    .appName("GeoPulse-Catchment-Analysis")
    .master("local[*]")
    .config(
        "spark.jars.packages",
        "org.apache.sedona:sedona-spark-3.5_2.12:1.7.1"
    )
    .getOrCreate()
)

sedona = SedonaContext.create(spark)

# Load store locations
stores = sedona.read.option("header", "true").csv(
    "data/stores/store_locations.csv"
)

stores.createOrReplaceTempView("stores")

# Generate accurate 500-metre catchment areas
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

