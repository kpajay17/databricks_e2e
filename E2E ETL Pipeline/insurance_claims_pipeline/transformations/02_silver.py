from pyspark import pipelines as dp
from pyspark.sql.functions import col, to_date


@dp.table(
    name="silver_claims",
    comment="Clean and validated insurance claims"
)
# data-quality rule.
@dp.expect_or_drop(
    "valid_claim_id",
    "claim_id IS NOT NULL"
)
@dp.expect_or_drop(
    "positive_claim_amount",
    "claim_amount > 0"
)
def silver_claims():

    return (
        spark.readStream
        .table("bronze_claims")

        .withColumn(
            "claim_amount",
            col("claim_amount").cast("double")
        )

        .withColumn(
            "claim_date",
            to_date("claim_date", "yyyy-MM-dd")
        )

        .filter(
            col("status").isin(
                "Approved",
                "Pending",
                "Rejected"
            )
        )
    )