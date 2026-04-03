"""Data transformation and preprocessing."""

import pandas as pd
import numpy as np
from src.utils.logger import get_logger

logger = get_logger(__name__)

def transform(df: pd.DataFrame) -> pd.DataFrame:
    """Apply transformations to data.

    Args:
        df: Raw DataFrame

    Returns:
        Transformed DataFrame
    """
    df = df.copy()

    df = df.fillna(df.median(numeric_only=True))
    df = df.fillna(df.mode().iloc[0])

    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        q1 = df[col].quantile(0.25)
        q3 = df[col].quantile(0.75)
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr
        df[col] = df[col].clip(lower_bound, upper_bound)

    logger.info(f"Transformed {len(df)} records")
    return df

def encode_categorical(df: pd.DataFrame) -> pd.DataFrame:
    """Encode categorical variables.

    Args:
        df: DataFrame

    Returns:
        DataFrame with encoded categories
    """
    df = df.copy()
    categorical_cols = df.select_dtypes(include=['object']).columns

    for col in categorical_cols:
        df[col] = pd.factorize(df[col])[0]

    logger.info(f"Encoded {len(categorical_cols)} categorical columns")
    return df
