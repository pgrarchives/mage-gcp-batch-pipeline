# Montgomery County Noise Complaints | Mage GCP Batch Pipeline

An end-to-end batch data engineering project developed during DataTalks.Club Data Engineering Zoomcamp. The project ingests Montgomery County noise complaint data, transforms it using Apache Spark, and produces analytical queries and dashboard reports.

## Architecture

County API → Mage ingestion → Cloud Storage → Dataproc / PySpark → BigQuery → Looker Studio.

## Project structure

- [Detailed project walkthrough](Project/Readme.md)
- [Spark notebook](Project/Spark/spark.ipynb)
- [BigQuery queries](Project/Bigquery/batch_analytics.sql)
- [Mage orchestration and Docker](Project/mage-zoomcamp/)
- [Dashboard report](Project/LookerStudio/final-result.pdf)

## Setup

Install Docker and Docker Compose. Configure your own GCP project, storage bucket and BigQuery dataset, using a least-privilege service identity. From Project/mage-zoomcamp, start the existing Docker Compose configuration and review the Mage pipelines. Execute the notebook and SQL with your own resource names.

## Data quality and limitations

Validate case-number uniqueness, date parsing, null close dates and ZIP codes. The original dataset is documented as containing 9,450 records; this count and live deployment have not been independently reproduced. Preserve the original course attribution and avoid committing cloud credentials.


## Reproducibility checks

[config/example.env](config/example.env) lists example cloud resource names; substitute them in the existing Mage configuration. Run `python -m unittest discover -s tests` from the repository root for an offline project-layout smoke test. The `.gitignore` excludes newly generated runtime artifacts and local credentials; historical tracked files are retained.
