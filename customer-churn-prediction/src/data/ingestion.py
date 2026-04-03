"""Data ingestion for customer data."""

import pandas as pd
from typing import Optional
from src.utils.logger import get_logger
from src.utils.config import settings

logger = get_logger(__name__)

def read_csv(path: str) -> pd.DataFrame:
    """Read CSV file.

    Args:
        path: CSV file path

    Returns:
        DataFrame
    """
    try:
        df = pd.read_csv(path)
        logger.info(f"Loaded {len(df)} records from {path}")
        return df
    except FileNotFoundError:
        logger.error(f"File not found: {path}")
        raise
    except Exception as e:
        logger.error(f"Error reading CSV: {e}")
        raise

def read_parquet(path: str) -> pd.DataFrame:
    """Read Parquet file."""
    try:
        df = pd.read_parquet(path)
        logger.info(f"Loaded {len(df)} records from {path}")
        return df
    except Exception as e:
        logger.error(f"Error reading Parquet: {e}")
        raise

def load_dataset(source: str = "csv") -> pd.DataFrame:
    """Load dataset from configured source.

    Args:
        source: Data source (csv, parquet, sql)

    Returns:
        Customer dataset
    """
    path = f"{settings.data_path}/customer_data.csv"

    if source == "csv":
        return read_csv(path)
    elif source == "parquet":
        return read_parquet(f"{settings.data_path}/customer_data.parquet")
    else:
        raise ValueError(f"Unknown source: {source}")
