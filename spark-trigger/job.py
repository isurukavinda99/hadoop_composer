from pyspark.sql import SparkSession
import sys

spark = SparkSession.builder.appName("HdfsAutoJob").getOrCreate()

file_path = sys.argv[1]

df = spark.read.csv(file_path, header=True, inferSchema=True)

print("=== NEW DATA RECEIVED ===")
df.show(5)
df.printSchema()

spark.stop()
