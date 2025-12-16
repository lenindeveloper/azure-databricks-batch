# Azure Databricks Batch Pipeline (ADLS Gen2 + Delta/Hudi)

## Overview
- Processes clickstream logs from ADLS Gen2 with PySpark on Databricks
- Writes curated partitioned Parquet (or Delta) to ADLS Gen2
- Optional Hudi upsert for incremental loads
- Publishes a demo page under `docs/` for GitHub Pages

## Architecture
- ADLS Gen2 (raw) → Databricks PySpark → ADLS Gen2 (curated) → Delta/Hudi

## Prerequisites
- Azure subscription, ADLS Gen2 storage account, Databricks workspace
- Storage account key or SAS (managed via Key Vault when possible)

## Files
- `databricks/schema.py`: Input schema definition
- `databricks/spark_job.py`: Batch job reading `abfss://` and writing curated Parquet
- `databricks/hudi_upsert.py`: Optional Hudi upsert to curated
- `docs/index.html`: Demo page for GitHub Pages

## Run (Databricks)
- Upload `databricks/` files to a Databricks repo or workspace
- Set Spark configs for ADLS Gen2 access
- Run `spark_job.py` as a job; verify outputs under `curated/metrics`
- Optionally run `hudi_upsert.py` to append/upsert

## GitHub
```
git init
git add .
git commit -m "Azure Databricks batch project"
git branch -M main
git remote add origin https://github.com/lenindeveloper/azure-databricks-batch.git
git push -u origin main
```

## GitHub Pages
- Settings → Pages → Source: `main` with folder `/docs`
- Demo URL: `https://lenindeveloper.github.io/azure-databricks-batch/`
