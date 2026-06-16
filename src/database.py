import os
import psycopg2


def get_db_connection():
    """Create a new database connection."""
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        port=os.environ.get("DB_PORT", 5432),
        dbname=os.environ.get("DB_NAME", "container_tracking"),
        user=os.environ.get("DB_USER", "dpw_api"),
        password=os.environ.get("DB_PASSWORD", ""),
    )
