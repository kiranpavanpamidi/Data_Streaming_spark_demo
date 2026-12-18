from pyspark.sql import SparkSession
from pyspark.sql.types import ( StructType, StructField,StringType, DoubleType)
from pyspark.sql.functions import sum , count 
spark = SparkSession.builder.appName("EcommerceStreaming").master("local[*]").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

schema = StructType([
    StructField("Transaction_ID", StringType(), True),
    StructField("Customer", StringType(), True),
    StructField("Product", StringType(), True),
    StructField("Amount", DoubleType(), True)
])  

orders = spark.readStream \
.option("header",True) \
.schema(schema) \
.csv("file:///home/hduser/kiran/data_stream/stream_input/")

customer_sales = orders.groupBy("Customer").agg(count("Transaction_ID").alias("Total_Orders"),sum("Amount").alias("Total_Sales"))

query = customer_sales.writeStream \
.outputMode("Complete") \
.format("console") \
.option("truncate",False) \
.option(
    "checkpointLocation",
    "file:///home/hduser/kiran/data_stream/checkpoint/"
) \
.trigger(processingTime = "5 seconds") \
.start()
# 6. Keep Streaming Application Running
print("\n===================================")
print(" E-COMMERCE STREAMING STARTED")
print("===================================")
print("Waiting for incoming CSV files...")
print("Press CTRL+C to stop.")

try:
    query.awaitTermination()

except KeyboardInterrupt:
    print("\nStopping Streaming Application...")
    query.stop()

finally:
    spark.stop()
    print("Spark Session Closed.")

