from pyspark.sql import SparkSession

# Start Spark
spark = SparkSession.builder.appName("Demo").getOrCreate()

# Sample data
data = [("Alice", 23), ("Bob", 30), ("Charlie", 19)]

# Create DataFrame
df = spark.createDataFrame(data, ["name", "age"])

# Show data
df.show()

# Filter rows
adults = df.filter(df.age >= 21)

print("Adults:")
adults.show()

# Stop Spark
spark.stop()