# databricks_e2e

This repo contains all Databricks concepts with practical, hands-on examples — Delta Lake operations, streaming ingestion with Auto Loader, an end-to-end medallion (Bronze → Silver → Gold) ETL pipeline, and Unity Catalog governance features like column masking.

## Repo Structure

```text
databricks_e2e/
├── Delta lake operations/          # Delta Lake table utilities (notebooks 1–6)
│   └── img/                        # Supporting screenshots/diagrams
├── E2E ETL Pipeline/
│   └── insurance_claims_pipeline/  # End-to-end claims processing pipeline
│       ├── ETL pipeline            # Driver notebook to run & inspect the pipeline
│       └── transformations/
│           ├── 01_bronze.py            # Auto Loader ingestion into bronze
│           ├── 02_silver.py            # Cleaned, validated silver layer
│           ├── 03_gold.py              # Aggregated gold layer
│           └── validate_and_quarantine.py  # Data-quality rules + quarantine logic
├── auto_loader                     # Auto Loader concepts, incl. Excel ingestion
├── Column Mask                     # Column masking / row-level governance demo
└── README.md
```

## What's Inside

### 1. Delta Lake Operations

A series of numbered notebooks covering core Delta Lake table features, each with practical examples and screenshots in `img/`:

| # | Notebook | Concepts Covered |
| --- | --- | --- |
| 1 | [Time_Travel & RESTORE](Delta%20lake%20operations/1.Time_Travel%20%26%20RESTORE) | Querying historical versions, `DESCRIBE HISTORY`, restoring a table to a previous version |
| 2 | [MERGE](Delta%20lake%20operations/2.MERGE) | Upserts, `MERGE INTO` for CDC-style sync |
| 3 | [OPTIMIZE & ZORDER](Delta%20lake%20operations/3.OPTIMIZE%20%26%20ZORDER) | File compaction, Z-ordering for data skipping |
| 4 | [Change Data Feed (CDF)](Delta%20lake%20operations/4.Change%20DataFeed(CDF)) | Enabling and reading the change data feed |
| 4a | [CDF Real time scenario](Delta%20lake%20operations/4a.CDF%20Real%20time%20scenario) | Practical streaming use case built on CDF |
| 5b | [Liquid Clustering](Delta%20lake%20operations/5b.Liquid%20Clustering) | `CLUSTER BY` as the modern alternative to partitioning/Z-order |
| 6 | [VACUUM](Delta%20lake%20operations/6.VACCUME) | Removing stale data files, retention settings |

### 2. E2E ETL Pipeline — Insurance Claims

A medallion-architecture pipeline for insurance claims data landing as CSV files in a Unity Catalog volume:

* **Bronze** (`01_bronze.py`): Auto Loader (`cloudFiles`) incrementally ingests raw claims CSVs from the landing volume into `insurance_demo.claims.bronze_claims`.
* **Silver** (`02_silver.py` + `validate_and_quarantine.py`): Deduplication and data-quality validation — invalid records (e.g. negative claim amounts) are quarantined, valid ones are written to `silver_claims`.
* **Gold** (`03_gold.py`): Aggregated reporting layer (`gold_claim_summary`) with claim counts, total and average claim amounts by state and claim type.
* **ETL pipeline** notebook: Driver notebook to drop/recreate the tables, monitor Auto Loader state via `cloud_files_state()`, and inspect each layer's output.

### 3. Auto Loader

Practical notes and examples for streaming file ingestion, including:

* Supported formats (CSV, JSON, Parquet, Avro, XML)
* Ingesting **Excel (.xlsx)** files — Auto Loader can't parse Excel directly, so the pattern is: ingest as `binaryFile`, then parse sheets with the `spark-excel` library
* Schema location, schema evolution (`addNewColumns`), and schema hints

### 4. Column Mask

Unity Catalog governance demo using SQL functions:

* An insurance claims table with sensitive columns (mobile number, claim amount)
* A `user_role_mapping` lookup table that maps users to roles and allowed countries (avoiding hardcoded emails in the mask function)
* Authorized users (Managers) see real values; unauthorized users (Agents) see masked values

## Getting Started

1. Open this repo in a Databricks workspace (or sync it to a Git folder).
2. Attach a compute cluster (serverless works for most notebooks).
3. Run the notebooks in order within each folder — Delta Lake notebooks are numbered by topic, and the ETL pipeline expects the `insurance_claims_pipeline` transformations scripts.

## Concepts Practiced

* Delta Lake: time travel, restore, MERGE, OPTIMIZE/ZORDER, Change Data Feed, liquid clustering, VACUUM
* Structured Streaming: Auto Loader, checkpointing (`cloud_files_state`), schema evolution
* Medallion architecture: Bronze / Silver / Gold layering with data validation and quarantining
* Unity Catalog: volumes, column masks, function-based row/column governance

