
from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("GeoPulse")
    .master("local[*]")
    .config("spark.driver.memory", "2g")
    .getOrCreate()
)

print("Apache Spark started successfully!")
print("Spark Version:", spark.version)

