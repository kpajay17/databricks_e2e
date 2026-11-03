from pyspark import pipelines as dp
from pyspark.sql.functions import col, current_timestamp


@dp.table(
    name="bronze_claims",
    comment="Raw insurance claims loaded incrementally using Auto Loader"
)
def bronze_claims():

    return (
        spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", "csv")
        .option("header", "true")
        .option("cloudFiles.inferColumnTypes", "true")
        .load("/Volumes/insurance_demo/claims/landing/claims/")
        .withColumn("ingestion_timestamp", current_timestamp())
        .select("*", col("_metadata.file_path").alias("source_file"))
    )
    # Why didn't we provide checkpointLocation?
    #This is an important advantage of ETL pipelines. The checkpoint location is automatically managed by the pipeline.
