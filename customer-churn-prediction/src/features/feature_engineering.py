"""Feature engineering for ML model."""

import pandas as pd
import numpy as np
from src.utils.logger import get_logger

logger = get_logger(__name__)

def create_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create new features from existing data.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with new features
    """
    df = df.copy()

    if "tenure" in df.columns:
        df["tenure_squared"] = df["tenure"] ** 2
        df["tenure_tenure_product"] = df["tenure"] * df["tenure"]

    if "total_charges" in df.columns and "monthly_charges" in df.columns:
        df["charges_ratio"] = df["total_charges"] / (df["monthly_charges"] + 1)

    if "age" in df.columns:
        df["age_group"] = pd.cut(df["age"], bins=[0, 25, 40, 60, 100])

    logger.info(f"Created features. Shape: {df.shape}")
    return df

def create_interaction_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create interaction features.

    Args:
        df: Input DataFrame

    Returns:
        DataFrame with interactions
    """
    df = df.copy()

    numeric_cols = df.select_dtypes(include=[np.number]).columns[:10]
    for i, col1 in enumerate(numeric_cols):
        for col2 in numeric_cols[i+1:]:
            df[f"{col1}_x_{col2}"] = df[col1] * df[col2]

    logger.info(f"Created interaction features")
    return df
