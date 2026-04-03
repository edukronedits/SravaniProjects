"""Data validation for quality checks."""

import pandas as pd
from src.utils.logger import get_logger
from typing import Dict, List

logger = get_logger(__name__)

def validate(df: pd.DataFrame) -> Dict[str, any]:
    """Validate data quality.

    Args:
        df: DataFrame to validate

    Returns:
        Validation report
    """
    report = {
        "valid": True,
        "checks": {}
    }

    report["checks"]["shape"] = {"rows": len(df), "cols": len(df.columns)}
    report["checks"]["missing_values"] = df.isnull().sum().to_dict()
    report["checks"]["duplicates"] = len(df) - len(df.drop_duplicates())
    report["checks"]["data_types"] = str(df.dtypes.to_dict())

    if df.isnull().sum().sum() > 0:
        logger.warning("Missing values detected")
        report["warnings"] = ["Missing values present"]

    logger.info(f"Validation report: {report}")
    return report

def check_required_columns(df: pd.DataFrame, required: List[str]) -> bool:
    """Check for required columns.

    Args:
        df: DataFrame
        required: Required columns

    Returns:
        Whether all required columns exist
    """
    missing = set(required) - set(df.columns)
    if missing:
        logger.error(f"Missing required columns: {missing}")
        return False
    return True

def get_data_quality_score(df: pd.DataFrame) -> float:
    """Calculate data quality score.

    Args:
        df: DataFrame

    Returns:
        Quality score (0-1)
    """
    score = 1.0
    missing_pct = df.isnull().sum().sum() / (len(df) * len(df.columns))
    score -= missing_pct * 0.5

    duplicate_pct = (len(df) - len(df.drop_duplicates())) / len(df)
    score -= duplicate_pct * 0.3

    return max(0.0, score)
