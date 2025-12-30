# Config file for S3 Paths and Project Settings

class ProjectConfig:
    # Base S3 Bucket (Replace with your actual bucket name)
    # For Databricks Community Edition, you might use DBFS paths like 'dbfs:/FileStore/medallion_project/'
    # or mount an S3 bucket.
    BASE_PATH = "s3://databricks-medallion-project/" 
    
    # Layer Paths
    BRONZE_PATH = f"{BASE_PATH}bronze/"
    SILVER_PATH = f"{BASE_PATH}silver/"
    GOLD_PATH = f"{BASE_PATH}gold/"
    
    # Source Data Path (Landing Zone)
    # In a real scenario, this is where raw files land from external systems
    LANDING_ZONE = f"{BASE_PATH}landing_zone/"
    
    # Table Names (for Hive Metastore / Unity Catalog)
    BRONZE_TABLE = "bronze_orders"
    SILVER_TABLE = "silver_orders"
    GOLD_DAILY_REVENUE = "gold_daily_revenue"
    GOLD_CUSTOMER_STATS = "gold_customer_stats"

# Helper to get paths (optional)
def get_config():
    return ProjectConfig
