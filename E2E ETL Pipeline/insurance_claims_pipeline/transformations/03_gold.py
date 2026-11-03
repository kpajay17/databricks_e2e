from pyspark import pipelines as dp
from pyspark.sql.functions import (
    count,
    sum as spark_sum,
    avg
)


@dp.materialized_view(
    name="gold_claim_summary",
    comment="Claims KPI summary by state and claim type"
)
def gold_claim_summary():

    return (
        spark.read
        .table("silver_claims")

        .groupBy(
            "state",
            "claim_type"
        )

        .agg(
            count("claim_id").alias("total_claims"),
            spark_sum("claim_amount").alias("total_claim_amount"),
            avg("claim_amount").alias("average_claim_amount")
        )
    )