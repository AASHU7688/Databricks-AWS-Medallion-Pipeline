# End-to-End Data Pipeline using AWS S3 and Databricks (Medallion Architecture)

## 📌 Project Overview
This project demonstrates a scalable **ETL (Extract, Transform, Load)** pipeline built using **Databricks (PySpark)** and **AWS S3**. It follows the industry-standard **Medallion Architecture** (Bronze, Silver, Gold layers) to process raw e-commerce transaction data into analytics-ready datasets.

The pipeline handles data ingestion, cleaning, schema enforcement, and aggregation, leveraging **Delta Lake** for ACID transactions and versioning.

## 🏗 Architecture
The project is organized into three logical layers:

1.  **Bronze Layer (Raw)**: Ingests raw CSV data from S3 with minimal transformation. Adds metadata (ingestion time).
2.  **Silver Layer (Cleaned)**: Performs data cleaning, deduplication, type casting, and null handling.
3.  **Gold Layer (Analytics)**: Aggregates data for business insights (e.g., Daily Revenue, Top Products).

See [architecture/architecture.md](architecture/architecture.md) for the detailed diagram.

## 📂 Project Structure
```
Databricks-AWS-Medallion-Pipeline/
│
├── notebooks/          # Databricks Notebooks (PySpark)
│   ├── bronze_layer.ipynb
│   ├── silver_layer.ipynb
│   └── gold_layer.ipynb
│
├── config/             # Configuration
│   └── s3_config.py    # S3 Paths and Settings
│
├── data/               # Local Data Generation
│   └── sample_dataset.csv
│
├── architecture/       # Documentation
│   └── architecture.md
│
├── generate_data.py    # Script to generate synthetic data
└── requirements.txt    # Dependencies for data generation
```

## 🚀 How to Run

### Prerequisites
- **Databricks Workspace** (Community Edition is sufficient).
- **AWS S3 Bucket** (or use DBFS for simulation).
- **Python 3.x** (for local data generation).

### Steps
1.  **Generate Data**:
    Run the Python script locally to generate the dataset.
    ```bash
    pip install -r requirements.txt
    python generate_data.py
    ```
    This will create `data/sample_dataset.csv`.

2.  **Upload Data**:
    - Upload `data/sample_dataset.csv` to your S3 bucket (e.g., `s3://my-bucket/landing_zone/`) or Databricks DBFS (`dbfs:/FileStore/medallion_project/landing_zone/`).

3.  **Configure Paths**:
    - Open `config/s3_config.py` and update `BASE_PATH` to match your S3/DBFS location.
    - *Note*: In Databricks, you can copy the content of `s3_config.py` into a cell or upload it as a library.

4.  **Run Notebooks**:
    - Import the notebooks into your Databricks Workspace.
    - Run them in order:
        1.  `bronze_layer.ipynb`
        2.  `silver_layer.ipynb`
        3.  `gold_layer.ipynb`

## 🎓 Resume & Interview Guide

### Project Description (Resume Ready)
> **End-to-End Data Pipeline with Databricks & AWS S3**
> Designed and implemented a scalable ETL pipeline using PySpark on Databricks to process large-scale e-commerce datasets. Adopted Medallion Architecture (Bronze/Silver/Gold) to ensure data quality and lineage. Utilized Delta Lake for ACID compliance and optimized storage. Performed data cleaning, schema enforcement, and complex aggregations to derive business KPIs like Daily Revenue and Product Performance.

### Key Concepts Demonstrated
- **Medallion Architecture**: Clear separation of raw, cleaned, and aggregated data.
- **Delta Lake**: Understanding of ACID transactions, time travel, and schema enforcement.
- **PySpark**: Proficient in DataFrame API, transformations, and actions.
- **Data Quality**: Handling nulls, duplicates, and type mismatches.
- **Cloud Integration**: Reading/Writing data from Cloud Storage (S3).

### Interview Talking Points
- **Why Delta Lake?** Explain how it solves issues with Parquet (no ACID, difficult updates) and enables schema enforcement.
- **Handling Duplicates:** Explain the logic in the Silver layer (dropping duplicates based on `order_id`).
- **Optimization:** Mention partitioning (e.g., by date) or caching if the dataset grows large.
- **Scalability:** How this pipeline can handle TBs of data by adding more worker nodes in the Spark cluster.
